# V2-249 (Command.handle) — Bộ test Hộp trắng (C2)
import smtplib
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import sendtestemail

pytestmark = pytest.mark.unit


def _make_cmd():
    out, err = [], []
    cmd = SimpleNamespace(
        stdout=SimpleNamespace(write=out.append),
        stderr=SimpleNamespace(write=err.append),
        style=SimpleNamespace(
            SUCCESS=lambda m: f"OK:{m}",
            ERROR=lambda m: f"ERR:{m}",
        ),
    )
    return cmd, out, err


def test_v2_249_c2_loop_zero_times(monkeypatch):
    """Phủ nhánh 2: L22→thoát hàm (vòng lặp 0 lần)."""
    cmd, out, err = _make_cmd()
    called = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: called.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=[])
    assert called == []
    assert out == []
    assert err == []


def test_v2_249_c2_loop_success_and_exceptions(monkeypatch):
    """Phủ nhánh 1 & 2: L22→L23 (lặp 3 lần: try thành công, except OSError, except SMTPException) rồi thoát."""
    cmd, out, err = _make_cmd()

    def fake_apply(**kw):
        addr = kw["kwargs"]["to"][0]
        if addr == "os@example.com":
            raise OSError("net err")
        if addr == "smtp@example.com":
            raise smtplib.SMTPException("smtp err")

    monkeypatch.setattr(sendtestemail.task_send_transient, "apply", fake_apply)
    sendtestemail.Command.handle(
        cmd, email=["ok@example.com", "os@example.com", "smtp@example.com"]
    )
    assert out == ["OK:Test email sent to ok@example.com"]
    assert err == [
        "ERR:Failed to send test email to os@example.com: net err",
        "ERR:Failed to send test email to smtp@example.com: smtp err",
    ]
