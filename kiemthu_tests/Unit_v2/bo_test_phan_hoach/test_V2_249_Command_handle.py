"""V2-249 (Command.handle) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `options["email"]` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-249 (Command.handle) — Bộ test Phân hoạch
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
            SUCCESS=lambda msg: f"SUCCESS:{msg}",
            ERROR=lambda msg: f"ERROR:{msg}",
        ),
    )
    return cmd, out, err


def test_v2_249_bb_01_empty_email_list(monkeypatch):
    cmd, out, err = _make_cmd()
    calls = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: calls.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=[])
    assert calls == []
    assert out == []
    assert err == []


def test_v2_249_bb_02_send_success(monkeypatch):
    cmd, out, err = _make_cmd()
    calls = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: calls.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=["a@example.com"])
    assert len(calls) == 1
    assert calls[0]["kwargs"]["to"] == ["a@example.com"]
    assert calls[0]["kwargs"]["subject"] == "pretalx test email"
    assert calls[0]["kwargs"]["html"] is None
    assert out == ["SUCCESS:Test email sent to a@example.com"]
    assert err == []


def test_v2_249_bb_03_oserror_handled(monkeypatch):
    cmd, out, err = _make_cmd()

    def raise_oserror(**_kw):
        raise OSError("conn refused")

    monkeypatch.setattr(sendtestemail.task_send_transient, "apply", raise_oserror)
    sendtestemail.Command.handle(cmd, email=["a@example.com"])
    assert out == []
    assert err == ["ERROR:Failed to send test email to a@example.com: conn refused"]


def test_v2_249_bb_04_smtp_exception_handled(monkeypatch):
    cmd, out, err = _make_cmd()

    def raise_smtp(**_kw):
        raise smtplib.SMTPException("smtp down")

    monkeypatch.setattr(sendtestemail.task_send_transient, "apply", raise_smtp)
    sendtestemail.Command.handle(cmd, email=["b@example.com"])
    assert out == []
    assert err == ["ERROR:Failed to send test email to b@example.com: smtp down"]


def test_v2_249_bb_05_missing_email_option_raises_keyerror():
    cmd, _out, _err = _make_cmd()
    with pytest.raises(KeyError):
        sendtestemail.Command.handle(cmd)
