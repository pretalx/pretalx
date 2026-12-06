# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-383` (`cancel_signup`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/submission/domain/signup.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_383_cancel_signup.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Submission | P1: đối tượng đề xuất hợp lệ | — |
| User | P1: người dùng hợp lệ | — |
| Đăng ký đã xác nhận của user cho submission | P1: không tồn tại (None); P2: tồn tại (signup hợp lệ) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-383-BB-01` | Phân hoạch | submission: P1; user: P1; đăng ký: P1 | _lock_submission trả locked; get_confirmed_signup_for_user(locked, user) trả None | cancel_signup(submission, user=user) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-383-BB-02` | Phân hoạch | submission: P1; user: P1; đăng ký: P2 | _lock_submission trả locked; get_confirmed_signup_for_user(locked, user) trả signup | cancel_signup(submission, user=user) | signup.state == AttendeeSignupStates.CANCELED, gọi signup.save(update_fields=["state"]), gọi signup.log_action(".cancel", person=user), trả về signup | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_383_cancel_signup.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_383_cancel_signup.py
"""V2-383 (cancel_signup) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): submission, user, đăng ký đã xác nhận của user cho submission
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from contextlib import nullcontext

from types import SimpleNamespace

from unittest.mock import MagicMock

from pretalx.submission.domain import signup as signup_mod

from pretalx.submission.domain.signup import cancel_signup

from pretalx.submission.enums import AttendeeSignupStates

def test_V2_383_BB_01_no_confirmed_signup_returns_none(monkeypatch):
    submission = SimpleNamespace(pk=1)
    locked = SimpleNamespace(pk=1, locked=True)
    user = SimpleNamespace(pk=2)

    monkeypatch.setattr(signup_mod.transaction, "atomic", nullcontext)
    lock_mock = MagicMock(return_value=locked)
    get_mock = MagicMock(return_value=None)
    monkeypatch.setattr(signup_mod, "_lock_submission", lock_mock)
    monkeypatch.setattr(signup_mod, "get_confirmed_signup_for_user", get_mock)

    result = cancel_signup(submission, user=user)
    assert result is None
    lock_mock.assert_called_once_with(submission)
    get_mock.assert_called_once_with(locked, user)

def test_V2_383_BB_02_confirmed_signup_is_canceled_saved_and_logged(monkeypatch):
    submission = SimpleNamespace(pk=1)
    locked = SimpleNamespace(pk=1, locked=True)
    user = SimpleNamespace(pk=2)
    signup = SimpleNamespace(
        state=AttendeeSignupStates.CONFIRMED,
        save=MagicMock(),
        log_action=MagicMock(),
    )

    monkeypatch.setattr(signup_mod.transaction, "atomic", nullcontext)
    monkeypatch.setattr(signup_mod, "_lock_submission", lambda s: locked)
    monkeypatch.setattr(
        signup_mod, "get_confirmed_signup_for_user", lambda s, u: signup
    )

    result = cancel_signup(submission, user=user)
    assert result is signup
    assert signup.state == AttendeeSignupStates.CANCELED
    signup.save.assert_called_once_with(update_fields=["state"])
    signup.log_action.assert_called_once_with(".cancel", person=user)
```
