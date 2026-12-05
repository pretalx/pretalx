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
