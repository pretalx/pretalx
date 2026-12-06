# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-323` (`AdminUserVerificationView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_323_AdminUserVerificationView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung['code'] | P1: mã user tồn tại → get_object_or_404 trả về user | P2: mã user không tồn tại → Http404 |
| Request.POST.get('state') | P1: EmailVerificationState.VERIFIED → cập nhật + messages.success; P2: EmailVerificationState.UNVERIFIED → cập nhật + messages.success | P3: giá trị khác (ví dụ 'invalid', '', None) → không cập nhật + messages.error |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-323-BB-01` | Phân hoạch | kwargs['code']: P1; state: P1 | user = User(code='ABC123') tồn tại | post(request(POST={'state': VERIFIED}), code='ABC123') | Gọi set_verification_state(user, VERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-02` | Phân hoạch | kwargs['code']: P1; state: P2 | user = User(code='ABC123') tồn tại | post(request(POST={'state': UNVERIFIED}), code='ABC123') | Gọi set_verification_state(user, UNVERIFIED, actor=request.user), gọi messages.success, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-03` | Phân hoạch | kwargs['code']: P1; state: P3 ('invalid') | user = User(code='ABC123') tồn tại | post(request(POST={'state': 'invalid'}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-04` | Phân hoạch | kwargs['code']: P1; state: P3 (None) | user = User(code='ABC123') tồn tại | post(request(POST={}), code='ABC123') | Không gọi set_verification_state, gọi messages.error, redirect tới orga:admin.user.detail | Đúng như kết quả mong đợi | **Pass** |
| `V2-323-BB-05` | Phân hoạch | kwargs['code']: P2 | get_object_or_404 phát sinh Http404 | post(request(POST={'state': VERIFIED}), code='MISSING') | Phát sinh Http404, không gọi set_verification_state | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_323_AdminUserVerificationView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_323_AdminUserVerificationView_post.py
"""V2-323 (AdminUserVerificationView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): kwargs['code'], request.POST.get('state')
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.http import Http404

from pretalx.common.text.phrases import phrases

from pretalx.orga.views import admin as admin_module

from pretalx.orga.views.admin import AdminUserVerificationView

from pretalx.person.enums import EmailVerificationState

def _patch_common(monkeypatch, user):
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(return_value=user))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    msg_success = MagicMock()
    msg_error = MagicMock()
    monkeypatch.setattr(admin_module.messages, "success", msg_success)
    monkeypatch.setattr(admin_module.messages, "error", msg_error)
    monkeypatch.setattr(
        admin_module, "reverse", MagicMock(return_value=f"/orga/admin/users/{user.code}/")
    )
    redirect_resp = SimpleNamespace(url=f"/orga/admin/users/{user.code}/")
    redirect_mock = MagicMock(return_value=redirect_resp)
    monkeypatch.setattr(admin_module, "redirect", redirect_mock)
    return set_state, msg_success, msg_error, redirect_mock, redirect_resp

def test_v2_323_bb_01_state_verified(monkeypatch):
    user = SimpleNamespace(code="ABC123")
    set_state, msg_success, msg_error, redirect_mock, redirect_resp = _patch_common(
        monkeypatch, user
    )
    actor = SimpleNamespace(pk=99)
    request = SimpleNamespace(POST={"state": EmailVerificationState.VERIFIED}, user=actor)

    resp = AdminUserVerificationView.post(SimpleNamespace(), request, code="ABC123")

    assert resp is redirect_resp
    set_state.assert_called_once_with(user, EmailVerificationState.VERIFIED, actor=actor)
    msg_success.assert_called_once_with(request, phrases.base.saved)
    msg_error.assert_not_called()
    redirect_mock.assert_called_once_with("/orga/admin/users/ABC123/")

def test_v2_323_bb_02_state_unverified(monkeypatch):
    user = SimpleNamespace(code="ABC123")
    set_state, msg_success, msg_error, _, redirect_resp = _patch_common(monkeypatch, user)
    actor = SimpleNamespace(pk=99)
    request = SimpleNamespace(POST={"state": EmailVerificationState.UNVERIFIED}, user=actor)

    resp = AdminUserVerificationView.post(SimpleNamespace(), request, code="ABC123")

    assert resp is redirect_resp
    set_state.assert_called_once_with(user, EmailVerificationState.UNVERIFIED, actor=actor)
    msg_success.assert_called_once_with(request, phrases.base.saved)
    msg_error.assert_not_called()

def test_v2_323_bb_03_state_invalid_string(monkeypatch):
    user = SimpleNamespace(code="ABC123")
    set_state, msg_success, msg_error, _, redirect_resp = _patch_common(monkeypatch, user)
    request = SimpleNamespace(POST={"state": "invalid"}, user=SimpleNamespace(pk=99))

    resp = AdminUserVerificationView.post(SimpleNamespace(), request, code="ABC123")

    assert resp is redirect_resp
    set_state.assert_not_called()
    msg_success.assert_not_called()
    msg_error.assert_called_once_with(request, phrases.base.error_saving_changes)

def test_v2_323_bb_04_state_missing(monkeypatch):
    user = SimpleNamespace(code="ABC123")
    set_state, msg_success, msg_error, _, redirect_resp = _patch_common(monkeypatch, user)
    request = SimpleNamespace(POST={}, user=SimpleNamespace(pk=99))

    resp = AdminUserVerificationView.post(SimpleNamespace(), request, code="ABC123")

    assert resp is redirect_resp
    set_state.assert_not_called()
    msg_success.assert_not_called()
    msg_error.assert_called_once_with(request, phrases.base.error_saving_changes)

def test_v2_323_bb_05_user_not_found_raises_404(monkeypatch):
    monkeypatch.setattr(admin_module, "get_object_or_404", MagicMock(side_effect=Http404()))
    set_state = MagicMock()
    monkeypatch.setattr(admin_module, "set_verification_state", set_state)
    request = SimpleNamespace(
        POST={"state": EmailVerificationState.VERIFIED},
        user=SimpleNamespace(pk=99),
    )

    with pytest.raises(Http404):
        AdminUserVerificationView.post(SimpleNamespace(), request, code="MISSING")

    set_state.assert_not_called()
```
