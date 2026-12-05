# U075 (log_initial) — Bộ test Biên
import os
from types import SimpleNamespace
import pytest
from pretalx.common.text import console


PG_DB = {"default": {"ENGINE": "django.db.backends.postgresql", "NAME": "pretalx"}}

IMG_WIDTH = 12

@pytest.fixture
def run_console(mocker, monkeypatch):
    def _run(euid=1000, config_files=("/etc/pretalx.cfg",), databases=PG_DB, plugins=(), debug=False):
        if euid is None:
            monkeypatch.delattr(os, "geteuid", raising=False)
        else:
            monkeypatch.setattr(os, "geteuid", lambda: euid, raising=False)
        mocker.patch.object(console, "settings", SimpleNamespace(
            CONFIG_FILES=list(config_files), DATABASES=databases, LOG_DIR="/var/log",
            PLUGINS=list(plugins), DEBUG=debug,
        ))
        mocks = SimpleNamespace(
            print_line=mocker.patch.object(console, "print_line"),
            start_box=mocker.patch.object(console, "start_box"),
            end_box=mocker.patch.object(console, "end_box"),
        )
        console.log_initial()
        mocks.box = [c for c in mocks.print_line.call_args_list if c.kwargs.get("box")]
        mocks.texts = [c.args[0] for c in mocks.box]
        return mocks
    return _run


@pytest.mark.parametrize('plugins, debug, plugin_lines, total', [(['a' * 44, 'b' * 46], False, 1, None)], ids=['U075-BB-07'])
def test_plugin_wrapping(run_console, plugins, debug, plugin_lines, total):
    m = run_console(plugins=plugins, debug=debug)
    idx = next(i for i, t in enumerate(m.texts) if "Plugins:" in t)
    rest = [t[IMG_WIDTH + 2:] for t in m.texts[idx + 1:]]
    continuation = [t for t in rest if t.startswith(" " * 11) and t.strip()]
    assert 1 + len(continuation) == plugin_lines
    if total:
        assert len(m.box) == total


def test_U075_BB_06(run_console):
    m = run_console(debug=True)
    assert len(m.box) == 7
    assert "DEVELOPMENT MODE, DO NOT USE IN PRODUCTION!" in m.texts[-1]
    assert m.box[-1].kwargs["bold"] is True
    assert "╰─╯" in m.texts[-1]
