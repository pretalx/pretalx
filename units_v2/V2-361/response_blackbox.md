# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-361` (`correct_unverified_email`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/verification.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_361_correct_unverified_email.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User.email_verification_state | P1: EmailVerificationState.UNVERIFIED → được phép sửa email | P2: trạng thái khác (ví dụ VERIFIED) → VerificationError |
| Address | P1: email duy nhất (kể cả có chữ hoa / khoảng trắng đầu cuối) → chuẩn hóa lower().strip(), lưu, gửi mail và ghi log | P2: email đã tồn tại (validate_email_unique ném ValidationError) → PendingEmailTakenError |
| Event, orga | P1: mặc định (event=None, orga=False); P2: tường minh (event=<obj>, orga=True) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-361-BB-01` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P1 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="  New@Example.COM  " | user.email == "new@example.com"; gọi user.save(update_fields=["email"]); gọi send_verification_mail(user, KIND_VERIFY, event=None, orga=False, free_pass=True); gọi user.log_action("pretalx.user.email.verification.correct", data={"old_email": "old@example.com", "new_email": "new@example.com"}) | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-02` | Phân hoạch | user.email_verification_state: P1; address: P1; event, orga: P2 | transaction.Atomic, validate_email_unique, send_verification_mail được stub | user(state=UNVERIFIED, email="old@example.com"), address="ok@example.com", event=ev, orga=True | send_verification_mail nhận event=ev, orga=True, free_pass=True | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-03` | Phân hoạch | user.email_verification_state: P2 | transaction.Atomic được stub | user(state=VERIFIED, email="old@example.com"), address="new@example.com" | Ném VerificationError("Only unverified accounts may correct their address directly"); không lưu/gửi mail | Đúng như kết quả mong đợi | **Pass** |
| `V2-361-BB-04` | Phân hoạch | user.email_verification_state: P1; address: P2 | validate_email_unique ném ValidationError("taken") | user(state=UNVERIFIED, email="old@example.com"), address="taken@example.com" | Ném PendingEmailTakenError với __cause__ là ValidationError; không lưu user, không gửi mail, không ghi log | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_361_correct_unverified_email.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_361_correct_unverified_email.py
"""V2-361 (correct_unverified_email) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user.email_verification_state, address, event, orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.core.exceptions import ValidationError

from django.db import transaction

from pretalx.person.domain import verification as ver_mod

from pretalx.person.domain.verification import (
    KIND_VERIFY,
    PendingEmailTakenError,
    VerificationError,
    correct_unverified_email,
)

from pretalx.person.enums import EmailVerificationState

pytestmark = pytest.mark.unit

def _stub_atomic(monkeypatch):
    monkeypatch.setattr(transaction.Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(transaction.Atomic, "__exit__", lambda self, *args: None)

def _make_user(state=EmailVerificationState.UNVERIFIED, email="old@example.com"):
    return SimpleNamespace(
        email_verification_state=state,
        email=email,
        save=MagicMock(),
        log_action=MagicMock(),
    )

def test_V2_361_BB_01(monkeypatch):
    _stub_atomic(monkeypatch)
    validate_mock = MagicMock()
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "validate_email_unique", validate_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    result = correct_unverified_email(user, "  New@Example.COM  ")

    assert result is None
    validate_mock.assert_called_once_with("new@example.com", exclude_user=user)
    assert user.email == "new@example.com"
    user.save.assert_called_once_with(update_fields=["email"])
    send_mock.assert_called_once_with(
        user, KIND_VERIFY, event=None, orga=False, free_pass=True
    )
    user.log_action.assert_called_once_with(
        "pretalx.user.email.verification.correct",
        data={"old_email": "old@example.com", "new_email": "new@example.com"},
    )

def test_V2_361_BB_02(monkeypatch):
    _stub_atomic(monkeypatch)
    monkeypatch.setattr(ver_mod, "validate_email_unique", MagicMock())
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    ev = SimpleNamespace(slug="ev1")
    correct_unverified_email(user, "ok@example.com", event=ev, orga=True)

    send_mock.assert_called_once_with(
        user, KIND_VERIFY, event=ev, orga=True, free_pass=True
    )

def test_V2_361_BB_03(monkeypatch):
    _stub_atomic(monkeypatch)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user(state=EmailVerificationState.VERIFIED)
    with pytest.raises(
        VerificationError,
        match="Only unverified accounts may correct their address directly",
    ):
        correct_unverified_email(user, "new@example.com")

    user.save.assert_not_called()
    send_mock.assert_not_called()
    user.log_action.assert_not_called()

def test_V2_361_BB_04(monkeypatch):
    _stub_atomic(monkeypatch)
    err = ValidationError("taken")
    monkeypatch.setattr(ver_mod, "validate_email_unique", MagicMock(side_effect=err))
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = _make_user()
    with pytest.raises(PendingEmailTakenError) as exc_info:
        correct_unverified_email(user, "taken@example.com")

    assert exc_info.value.__cause__ is err
    assert user.email == "old@example.com"
    user.save.assert_not_called()
    send_mock.assert_not_called()
    user.log_action.assert_not_called()
```
