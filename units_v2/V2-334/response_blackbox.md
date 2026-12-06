# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-334` (`InvitationView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_334_InvitationView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.user.is_anonymous | P1: False (người dùng đã đăng nhập); P2: True (người dùng ẩn danh) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-334-BB-01` | Phân hoạch | user.is_anonymous: P1 (False) | request.user.is_anonymous = False, invitation.email = "a@example.com", stub accept_team_invite, promote_on_invitation_match, messages.info, reverse | view.post(request) | Gọi accept_team_invite(invitation, user=user), promote_on_invitation_match(user, "a@example.com"), messages.info(request, "You are now part of the team!") và trả về redirect 302 tới reverse("orga:event.list") | Đúng như kết quả mong đợi | **Pass** |
| `V2-334-BB-02` | Phân hoạch | user.is_anonymous: P2 (True) | request.user.is_anonymous = True, stub super().post | view.post(request, token="xyz") | Không gọi accept_team_invite, promote_on_invitation_match, messages.info; trả về kết quả super().post(request, token="xyz") | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_334_InvitationView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_334_InvitationView_post.py
"""V2-334 (InvitationView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.request.user.is_anonymous
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

from unittest.mock import MagicMock

import pytest

from django.utils.translation import override

from pretalx.orga.views import event as event_views

from pretalx.orga.views.event import InvitationView

pytestmark = pytest.mark.unit

def test_v2_334_bb_01_authenticated_user(monkeypatch):
    """V2-334-BB-01: user.is_anonymous == False -> accept invite, promote, message và redirect."""
    view = InvitationView()
    user = SimpleNamespace(is_anonymous=False, pk=7)
    view.request = SimpleNamespace(user=user)
    view.invitation = SimpleNamespace(email="a@example.com")

    accept_mock = MagicMock()
    promote_mock = MagicMock()
    info_mock = MagicMock()
    super_mock = MagicMock()

    monkeypatch.setattr(event_views, "accept_team_invite", accept_mock)
    monkeypatch.setattr(event_views, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(event_views.messages, "info", info_mock)
    monkeypatch.setattr(event_views, "reverse", lambda name: "/orga/event/")
    monkeypatch.setattr(InvitationView.__mro__[1], "post", super_mock, raising=False)

    with override("en"):
        res = view.post(view.request)

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/"
    accept_mock.assert_called_once_with(view.invitation, user=user)
    promote_mock.assert_called_once_with(user, "a@example.com")
    info_mock.assert_called_once()
    assert str(info_mock.call_args[0][1]) == "You are now part of the team!"
    super_mock.assert_not_called()

def test_v2_334_bb_02_anonymous_user(monkeypatch):
    """V2-334-BB-02: user.is_anonymous == True -> gọi super().post."""
    view = InvitationView()
    view.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    view.invitation = SimpleNamespace(email="a@example.com")

    accept_mock = MagicMock()
    promote_mock = MagicMock()
    info_mock = MagicMock()
    super_mock = MagicMock(return_value="SUPER_POST")

    monkeypatch.setattr(event_views, "accept_team_invite", accept_mock)
    monkeypatch.setattr(event_views, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(event_views.messages, "info", info_mock)
    monkeypatch.setattr(InvitationView.__mro__[1], "post", super_mock, raising=False)

    res = view.post(view.request, token="xyz")

    assert res == "SUPER_POST"
    accept_mock.assert_not_called()
    promote_mock.assert_not_called()
    info_mock.assert_not_called()
    super_mock.assert_called_once_with(view.request, token="xyz")
```
