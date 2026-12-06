# Câu trả lời AI — Bước 2: Thiết kế Bộ Test Hộp đen hợp nhất `V2-233` (`SubmissionInviteAcceptView.post`)

> Phản hồi cho [prompt_hop_den.md](./prompt_hop_den.md) · Phương pháp: Biên mạnh (Robust BVA) + Phân hoạch yếu (Weak ECT), không cấy lỗi.

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_233_SubmissionInviteAcceptView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.can_accept_invite | P1: False → báo lỗi và redirect về self.request.event.urls.user; P2: True → chấp nhận lời mời và redirect về cfp:event.user.view | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-233-BB-01` | Phân hoạch | self.can_accept_invite: P1 | can_accept_invite = False; event.urls.user = '/ev/me/' | view.post(request) | Gọi messages.error, không gọi accept_invitation/promote_on_invitation_match, redirect về '/ev/me/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-233-BB-02` | Phân hoạch | self.can_accept_invite: P2 | can_accept_invite = True; invitation.email = 's@example.com'; event.slug = 'ev' | view.post(request) | Gọi accept_invitation, promote_on_invitation_match, messages.success, redirect về ('cfp:event.user.view', event='ev') | Đúng như kết quả mong đợi | **Pass** |

## 4. File test Pytest duy nhất (`kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_233_SubmissionInviteAcceptView_post.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_233_SubmissionInviteAcceptView_post.py
"""V2-233 (SubmissionInviteAcceptView.post) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh: Không có biến mang biên số — chỉ phân hoạch tương đương yếu.
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.can_accept_invite
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace

import pytest

from django.db.transaction import Atomic

from pretalx.cfp.views import user as user_views

from pretalx.cfp.views.user import SubmissionInviteAcceptView

pytestmark = pytest.mark.unit

def _stub_deps(monkeypatch):
    calls = {
        "error": [],
        "success": [],
        "accept": [],
        "promote": [],
        "redirect": [],
    }
    monkeypatch.setattr(Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *exc: False)
    monkeypatch.setattr(
        user_views.messages, "error", lambda req, msg: calls["error"].append((req, str(msg)))
    )
    monkeypatch.setattr(
        user_views.messages, "success", lambda req, msg: calls["success"].append((req, str(msg)))
    )
    monkeypatch.setattr(
        user_views, "accept_invitation", lambda inv, user: calls["accept"].append((inv, user))
    )
    monkeypatch.setattr(
        user_views,
        "promote_on_invitation_match",
        lambda user, email: calls["promote"].append((user, email)),
    )

    def fake_redirect(*args, **kwargs):
        calls["redirect"].append((args, kwargs))
        return ("REDIRECT", args, kwargs)

    monkeypatch.setattr(user_views, "redirect", fake_redirect)
    return calls

def test_V2_233_BB_01_cannot_accept_invite_shows_error_and_redirects(monkeypatch):
    calls = _stub_deps(monkeypatch)
    user = SimpleNamespace(id=1)
    event = SimpleNamespace(slug="ev", urls=SimpleNamespace(user="/ev/me/"))
    request = SimpleNamespace(user=user, event=event)
    view = SubmissionInviteAcceptView()
    view.request = request
    view.__dict__["can_accept_invite"] = False
    view.__dict__["invitation"] = SimpleNamespace(email="s@example.com")

    res = view.post(request)

    assert res == ("REDIRECT", ("/ev/me/",), {})
    assert len(calls["error"]) == 1
    assert "cannot accept" in calls["error"][0][1].lower()
    assert calls["accept"] == []
    assert calls["promote"] == []
    assert calls["success"] == []

def test_V2_233_BB_02_can_accept_invite_accepts_promotes_and_redirects(monkeypatch):
    calls = _stub_deps(monkeypatch)
    user = SimpleNamespace(id=2)
    event = SimpleNamespace(slug="ev", urls=SimpleNamespace(user="/ev/me/"))
    request = SimpleNamespace(user=user, event=event)
    invitation = SimpleNamespace(email="s@example.com")
    view = SubmissionInviteAcceptView()
    view.request = request
    view.__dict__["can_accept_invite"] = True
    view.__dict__["invitation"] = invitation

    res = view.post(request)

    assert res == ("REDIRECT", ("cfp:event.user.view",), {"event": "ev"})
    assert calls["accept"] == [(invitation, user)]
    assert calls["promote"] == [(user, "s@example.com")]
    assert len(calls["success"]) == 1
    assert calls["error"] == []
```
