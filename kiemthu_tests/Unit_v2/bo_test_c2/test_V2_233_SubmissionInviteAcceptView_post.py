# V2-233 (SubmissionInviteAcceptView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.db.transaction import Atomic

from pretalx.cfp.views import user as user_views
from pretalx.cfp.views.user import SubmissionInviteAcceptView

pytestmark = pytest.mark.unit


def _stub_all(monkeypatch):
    log = []
    monkeypatch.setattr(Atomic, "__enter__", lambda self: None)
    monkeypatch.setattr(Atomic, "__exit__", lambda self, *exc: False)
    monkeypatch.setattr(user_views.messages, "error", lambda req, msg: log.append(("error", str(msg))))
    monkeypatch.setattr(user_views.messages, "success", lambda req, msg: log.append(("success", str(msg))))
    monkeypatch.setattr(user_views, "accept_invitation", lambda inv, user: log.append(("accept", inv, user)))
    monkeypatch.setattr(user_views, "promote_on_invitation_match", lambda user, email: log.append(("promote", user, email)))
    monkeypatch.setattr(user_views, "redirect", lambda *a, **kw: ("redirect", a, kw))
    return log


def test_V2_233_C2_branch_L736_true_cannot_accept(monkeypatch):
    """Nhánh L736→L737 (Đúng): not self.can_accept_invite là True."""
    log = _stub_all(monkeypatch)
    req = SimpleNamespace(
        user=SimpleNamespace(id=10),
        event=SimpleNamespace(slug="conf", urls=SimpleNamespace(user="/conf/me/")),
    )
    view = SubmissionInviteAcceptView()
    view.request = req
    view.__dict__["can_accept_invite"] = False

    res = view.post(req)

    assert res == ("redirect", ("/conf/me/",), {})
    assert len(log) == 1 and log[0][0] == "error"


def test_V2_233_C2_branch_L736_false_can_accept(monkeypatch):
    """Nhánh L736→L739 (Sai): self.can_accept_invite là True."""
    log = _stub_all(monkeypatch)
    user = SimpleNamespace(id=11)
    inv = SimpleNamespace(email="invitee@example.com")
    req = SimpleNamespace(
        user=user,
        event=SimpleNamespace(slug="conf", urls=SimpleNamespace(user="/conf/me/")),
    )
    view = SubmissionInviteAcceptView()
    view.request = req
    view.__dict__["can_accept_invite"] = True
    view.__dict__["invitation"] = inv

    res = view.post(req)

    assert res == ("redirect", ("cfp:event.user.view",), {"event": "conf"})
    assert [item[0] for item in log] == ["accept", "promote", "success"]
    assert log[0] == ("accept", inv, user)
    assert log[1] == ("promote", user, "invitee@example.com")
