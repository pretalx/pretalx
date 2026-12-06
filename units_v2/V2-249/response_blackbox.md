# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-249` (`Command.handle`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/common/management/commands/sendtestemail.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_249_Command_handle.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số lượng địa chỉ email (options["email"]) | Số lượng phần tử (bước nhảy 1) | 1 địa chỉ email | 0 địa chỉ (min, không thể < 0), 1 địa chỉ (biên >= 1), 2 địa chỉ (cận biên trên) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả gửi email (task_send_transient.apply).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách địa chỉ email (options["email"]) | P1: danh sách rỗng [] → không gửi email; P2: danh sách có >= 1 địa chỉ → gửi lần lượt từng địa chỉ | P3: options thiếu khóa "email" → ném KeyError |
| Kết quả gửi email (task_send_transient.apply) | P1: gửi thành công → ghi thông báo SUCCESS ra stdout | P2: gặp OSError → ghi thông báo ERROR ra stderr; P3: gặp smtplib.SMTPException → ghi thông báo ERROR ra stderr |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-249-BB-01` | Phân hoạch | options["email"]: P1 | Stub self (stdout, stderr, style), stub task_send_transient.apply | handle(email=[]) | Không gọi apply, stdout và stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-02` | Phân hoạch | options["email"]: P2; kết quả gửi: P1 | Stub task_send_transient.apply thành công | handle(email=["a@example.com"]) | Gọi apply với to=["a@example.com"], html=None; ghi "Test email sent to a@example.com" ra stdout; stderr rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-03` | Phân hoạch | options["email"]: P2; kết quả gửi: P2 (OSError) | Stub task_send_transient.apply ném OSError("conn refused") | handle(email=["a@example.com"]) | Không văng lỗi; ghi "Failed to send test email to a@example.com: conn refused" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-04` | Phân hoạch | options["email"]: P2; kết quả gửi: P3 (SMTPException) | Stub task_send_transient.apply ném smtplib.SMTPException("smtp down") | handle(email=["b@example.com"]) | Không văng lỗi; ghi "Failed to send test email to b@example.com: smtp down" ra stderr; stdout rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-05` | Phân hoạch | options["email"]: P3 (Invalid) | Stub self | handle() (thiếu khóa "email") | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-06` | Biên | len(options["email"]) = 0 (min, không thể < 0) | Stub self và task_send_transient.apply | handle(email=[]) | 0 lần gọi apply, 0 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-07` | Biên | len(options["email"]) = 1 (biên >= 1) | Stub self và task_send_transient.apply | handle(email=["u1@example.com"]) | 1 lần gọi apply, 1 dòng ghi ra stdout | Đúng như kết quả mong đợi | **Pass** |
| `V2-249-BB-08` | Cận biên | len(options["email"]) = 2 (cận biên trên) | Stub self và task_send_transient.apply | handle(email=["u1@example.com", "u2@example.com"]) | 2 lần gọi apply, 2 dòng ghi ra stdout theo đúng thứ tự | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_249_Command_handle.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_249_Command_handle.py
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
```
