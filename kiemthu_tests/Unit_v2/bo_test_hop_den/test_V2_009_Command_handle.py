"""V2-009 (Command.handle) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): is_non_interactive(options), print_sql, unsafe_disable_scopes, Input [self] → event (slug), no_startup / PYTHONSTARTUP, Input [self] → interface / IPython
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import logging

import os

import sys

from io import StringIO

from pathlib import Path

from types import SimpleNamespace

import pytest

from django.core.management import call_command

from django.core.management.commands import shell as base_shell

from django.db import connection

from pretalx.common.management.commands.shell import Command

from tests.factories import EventFactory

@pytest.mark.django_db
def test_U046_BB_01(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = EventFactory(slug="demo")
    captured = {}

    def _fake_handle(self, *args, **options):
        captured["startup"] = os.environ.get("PYTHONSTARTUP")
        captured["content"] = Path(captured["startup"]).read_text()

    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    out = StringIO()
    call_command("shell", event="  DEMO ", interface="python", stdout=out)
    assert "event = Event.objects.get(slug='demo')" in captured["content"]
    assert ">>> event" in out.getvalue()
    assert repr(event) in out.getvalue()
    assert "PYTHONSTARTUP" not in os.environ
    assert not Path(captured["startup"]).exists()

@pytest.mark.django_db
def test_U046_BB_02(mocker):
    logger = logging.getLogger("django.db.backends")
    orig_handlers = list(logger.handlers)
    orig_level = logger.level
    logger.handlers.clear()
    captured = {}

    def _fake_handle(self, *args, **options):
        captured["verbosity"] = options["verbosity"]

    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    try:
        call_command("shell", print_sql=True, unsafe_disable_scopes=True, command="1")
        assert captured["verbosity"] == 0
        assert connection.force_debug_cursor is True
        assert logger.level == logging.DEBUG
        assert len(logger.handlers) == 1
    finally:
        logger.handlers = orig_handlers
        logger.setLevel(orig_level)
        connection.force_debug_cursor = False

@pytest.mark.django_db
def test_U046_BB_03(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    EventFactory(slug="demo")
    captured = {}

    def _fake_handle(self, *args, **options):
        captured["startup"] = os.environ.get("PYTHONSTARTUP")

    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", _fake_handle)
    call_command("shell", event="demo", no_startup=True)
    assert captured["startup"] is None

@pytest.mark.django_db
def test_U046_BB_04(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    event = EventFactory(slug="demo")
    mocker.patch.dict(sys.modules, {"IPython": SimpleNamespace()})
    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", return_value=None)
    out = StringIO()
    call_command("shell", event="demo", stdout=out)
    assert "In [0]: event" in out.getvalue()
    assert f"Out[0]: {repr(event)}" in out.getvalue()

@pytest.mark.django_db
def test_U046_BB_05(monkeypatch, mocker):
    monkeypatch.delenv("PYTHONSTARTUP", raising=False)
    EventFactory(slug="demo")
    mocker.patch.dict(sys.modules, {"IPython": None})
    mocker.patch.object(Command, "is_non_interactive", return_value=False)
    mocker.patch.object(base_shell.Command, "handle", return_value=None)
    out = StringIO()
    call_command("shell", event="demo", stdout=out)
    assert ">>> event" in out.getvalue()

@pytest.mark.django_db
@pytest.mark.parametrize(
    "kwargs, expected_msg",
    [
        ({}, "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"),
        ({"event": ""}, "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"),
        ({"event": "nope"}, "Event not found!"),
    ],
    ids=["U046-BB-06", "U046-BB-07", "U046-BB-08"],
)
def test_shell_error_exits(kwargs, expected_msg):
    out = StringIO()
    with pytest.raises(SystemExit) as exc:
        call_command("shell", stdout=out, **kwargs)
    assert exc.value.code == -1
    assert expected_msg in out.getvalue()
