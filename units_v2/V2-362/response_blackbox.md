# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-362` (`finalize_registration`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/person/domain/verification.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_362_finalize_registration.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User, invited_email (kết quả đối khớp lời mời) | P1: khớp lời mời (promote_on_invitation_match → True) → kết thúc sớm, không gửi mail; P2: không khớp (False) → gửi mail xác minh | không có |
| Event, orga | P1: mặc định (event=None, orga=False); P2: tường minh (event=<obj>, orga=True) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-362-BB-01` | Phân hoạch | user, invited_email: P1 | promote_on_invitation_match -> True; send_verification_mail được stub | finalize_registration(user, invited_email="inv@example.com") | Gọi promote_on_invitation_match(user, "inv@example.com"); không gọi send_verification_mail; trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-362-BB-02` | Phân hoạch | user, invited_email: P2; event, orga: P1 | promote_on_invitation_match -> False; send_verification_mail được stub | finalize_registration(user) | Gọi promote_on_invitation_match(user, None) và send_verification_mail(user, KIND_VERIFY, event=None, orga=False); trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-362-BB-03` | Phân hoạch | user, invited_email: P2; event, orga: P2 | promote_on_invitation_match -> False; send_verification_mail được stub | finalize_registration(user, event=ev, orga=True, invited_email="other@example.com") | Gọi send_verification_mail(user, KIND_VERIFY, event=ev, orga=True); trả về None | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_362_finalize_registration.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_362_finalize_registration.py
"""V2-362 (finalize_registration) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): user, invited_email (kết quả đối khớp lời mời), event, orga
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from pretalx.person.domain import verification as ver_mod

from pretalx.person.domain.verification import KIND_VERIFY, finalize_registration

pytestmark = pytest.mark.unit

def test_V2_362_BB_01(monkeypatch):
    promote_mock = MagicMock(return_value=True)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="inv@example.com")
    res = finalize_registration(user, invited_email="inv@example.com")

    assert res is None
    promote_mock.assert_called_once_with(user, "inv@example.com")
    send_mock.assert_not_called()

def test_V2_362_BB_02(monkeypatch):
    promote_mock = MagicMock(return_value=False)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="u@example.com")
    res = finalize_registration(user)

    assert res is None
    promote_mock.assert_called_once_with(user, None)
    send_mock.assert_called_once_with(user, KIND_VERIFY, event=None, orga=False)

def test_V2_362_BB_03(monkeypatch):
    promote_mock = MagicMock(return_value=False)
    send_mock = MagicMock()
    monkeypatch.setattr(ver_mod, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(ver_mod, "send_verification_mail", send_mock)

    user = SimpleNamespace(email="u@example.com")
    ev = SimpleNamespace(slug="ev1")
    res = finalize_registration(
        user, event=ev, orga=True, invited_email="other@example.com"
    )

    assert res is None
    promote_mock.assert_called_once_with(user, "other@example.com")
    send_mock.assert_called_once_with(user, KIND_VERIFY, event=ev, orga=True)
```
