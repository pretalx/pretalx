import builtins
from contextlib import nullcontext
from io import StringIO
import logging
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest
from django.core.management.base import OutputWrapper
from django.core.management.commands import shell as django_shell

from pretalx.common.management.commands import shell as shell_mod

pytestmark = pytest.mark.unit


def _make_command(monkeypatch, *, non_interactive=False):
    cmd = shell_mod.Command()
    cmd._buffer = StringIO()
    cmd.stdout = OutputWrapper(cmd._buffer)
    cmd.style = SimpleNamespace(
        SUCCESS=lambda text: f"[S]{text}",
        ERROR=lambda text: f"[E]{text}",
    )
    monkeypatch.setattr(cmd, "is_non_interactive", lambda options: non_interactive)
    return cmd


def test_handle_unsafe_disable_scopes_and_print_sql(monkeypatch):
    cmd = _make_command(monkeypatch, non_interactive=True)
    logger = logging.getLogger("django.db.backends")
    orig_handlers = list(logger.handlers)
    orig_level = logger.level
    logger.handlers = []

    super_calls = []
    monkeypatch.setattr(
        django_shell.Command,
        "handle",
        lambda self, *args, **options: super_calls.append(options) or "super-ok",
    )
    monkeypatch.setattr(shell_mod, "scopes_disabled", lambda: nullcontext())
    monkeypatch.setattr(
        shell_mod, "connection", SimpleNamespace(force_debug_cursor=False)
    )

    try:
        result = cmd.handle(
            print_sql=True, unsafe_disable_scopes=True, verbosity=2
        )
        assert result == "super-ok"
        assert super_calls == [{"verbosity": 0}]
        assert shell_mod.connection.force_debug_cursor is True
        assert len(logger.handlers) == 1

        # Second call with existing handler covers False branch of `if not logger.handlers:`
        result2 = cmd.handle(
            print_sql=True, unsafe_disable_scopes=True, verbosity=2
        )
        assert result2 == "super-ok"
        assert len(logger.handlers) == 1
    finally:
        logger.handlers = orig_handlers
        logger.setLevel(orig_level)


def test_handle_missing_event_flag_exits(monkeypatch):
    cmd = _make_command(monkeypatch)

    with pytest.raises(SystemExit) as exc:
        cmd.handle(no_startup=False)

    assert exc.value.code == -1
    assert "Call this command with an --event" in cmd._buffer.getvalue()


def test_handle_unknown_event_exits(monkeypatch):
    cmd = _make_command(monkeypatch)
    monkeypatch.setattr(
        shell_mod.Event.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: None),
    )

    with pytest.raises(SystemExit) as exc:
        cmd.handle(event=" missing ", no_startup=False)

    assert exc.value.code == -1
    assert "Event not found!" in cmd._buffer.getvalue()


def test_handle_skips_startup_when_no_startup_is_true(monkeypatch):
    cmd = _make_command(monkeypatch)
    event = SimpleNamespace(slug="conf25")
    monkeypatch.setattr(
        shell_mod.Event.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: event),
    )
    scoped = []
    monkeypatch.setattr(
        shell_mod,
        "scope",
        lambda **kwargs: scoped.append(kwargs) or nullcontext(),
    )
    monkeypatch.setattr(
        django_shell.Command, "handle", lambda self, *args, **options: "no-startup-ok"
    )

    result = cmd.handle(event="conf25", no_startup=True)

    assert result == "no-startup-ok"
    assert cmd.scoped_event is event
    assert scoped == [{"event": event}]


def test_handle_interactive_ipython_style_and_cleanup(monkeypatch):
    cmd = _make_command(monkeypatch)
    event = SimpleNamespace(slug="conf25")
    monkeypatch.setattr(
        shell_mod.Event.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: event),
    )
    monkeypatch.setattr(shell_mod, "scope", lambda **kwargs: nullcontext())
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    monkeypatch.setitem(sys.modules, "IPython", SimpleNamespace())

    seen_startup = []

    def fake_super_handle(self, *args, **options):
        seen_startup.append(shell_mod.os.environ.get("PYTHONSTARTUP"))
        return "ipython-ok"

    monkeypatch.setattr(django_shell.Command, "handle", fake_super_handle)

    result = cmd.handle(event="conf25", no_startup=False, interface="ipython")

    assert result == "ipython-ok"
    assert "In [0]: event" in cmd._buffer.getvalue()
    assert "PYTHONSTARTUP" not in shell_mod.os.environ
    assert seen_startup[0] is not None
    assert not Path(seen_startup[0]).exists()


def test_handle_interactive_python_interface_and_missing_startup_file(monkeypatch):
    cmd = _make_command(monkeypatch)
    event = SimpleNamespace(slug="conf25")
    monkeypatch.setattr(
        shell_mod.Event.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: event),
    )
    monkeypatch.setattr(shell_mod, "scope", lambda **kwargs: nullcontext())
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)

    def fake_super_handle(self, *args, **options):
        # Delete the startup file before finally runs to cover `startup_file.exists()` == False
        Path(shell_mod.os.environ["PYTHONSTARTUP"]).unlink()
        return "python-ok"

    monkeypatch.setattr(django_shell.Command, "handle", fake_super_handle)

    result = cmd.handle(event="conf25", no_startup=False, interface="python")

    assert result == "python-ok"
    assert ">>> event" in cmd._buffer.getvalue()


def test_handle_interactive_without_ipython_and_tempfile_failure(monkeypatch):
    cmd = _make_command(monkeypatch)
    event = SimpleNamespace(slug="conf25")
    monkeypatch.setattr(
        shell_mod.Event.objects,
        "filter",
        lambda **kwargs: SimpleNamespace(first=lambda: event),
    )
    monkeypatch.setattr(shell_mod, "scope", lambda **kwargs: nullcontext())
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)

    orig_import = builtins.__import__

    def fake_import(name, *args, **kwargs):
        if name == "IPython":
            raise ImportError("no ipython")
        return orig_import(name, *args, **kwargs)

    monkeypatch.setattr(builtins, "__import__", fake_import)
    monkeypatch.setattr(
        django_shell.Command, "handle", lambda self, *args, **options: "fallback-ok"
    )

    result = cmd.handle(event="conf25", no_startup=False)
    assert result == "fallback-ok"
    assert ">>> event" in cmd._buffer.getvalue()

    # Also cover `if startup_file_name:` == False when NamedTemporaryFile raises
    monkeypatch.setattr(
        shell_mod.tempfile,
        "NamedTemporaryFile",
        lambda **kwargs: (_ for _ in ()).throw(OSError("disk full")),
    )
    with pytest.raises(OSError, match="disk full"):
        cmd.handle(event="conf25", no_startup=False)
