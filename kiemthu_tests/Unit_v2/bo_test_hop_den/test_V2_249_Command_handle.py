"""V2-249 (Command.handle) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): options["email"]
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

import smtplib
from types import SimpleNamespace
import pytest
from pretalx.common.management.commands import sendtestemail

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_cmd_bva():
    out, err = [], []
    cmd = SimpleNamespace(
        stdout=SimpleNamespace(write=out.append),
        stderr=SimpleNamespace(write=err.append),
        style=SimpleNamespace(SUCCESS=lambda m: m, ERROR=lambda m: m),
    )
    return cmd, out, err

@pytest.mark.parametrize(
    ("emails", "expected_count"),
    [
        ([], 0),
        (["u1@example.com"], 1),
        (["u1@example.com", "u2@example.com"], 2),
    ],
)
def test_v2_249_bva_email_list_length(monkeypatch, emails, expected_count):
    cmd, out, err = _make_cmd_bva()
    calls = []
    monkeypatch.setattr(
        sendtestemail.task_send_transient, "apply", lambda **kw: calls.append(kw)
    )
    sendtestemail.Command.handle(cmd, email=emails)
    assert len(calls) == expected_count
    assert len(out) == expected_count
    assert err == []
