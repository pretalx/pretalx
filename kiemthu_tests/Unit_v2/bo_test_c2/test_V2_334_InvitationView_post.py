# V2-334 (InvitationView.post) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from pretalx.orga.views import event as event_views
from pretalx.orga.views.event import InvitationView

pytestmark = pytest.mark.unit


def test_v2_334_c2_branch_true_not_anonymous(monkeypatch):
    """Nhánh C2: L555→L556 (Đúng) - not self.request.user.is_anonymous là True."""
    view = InvitationView()
    user = SimpleNamespace(is_anonymous=False)
    view.request = SimpleNamespace(user=user)
    view.invitation = SimpleNamespace(email="x@example.com")

    accept_mock = MagicMock()
    promote_mock = MagicMock()
    info_mock = MagicMock()
    monkeypatch.setattr(event_views, "accept_team_invite", accept_mock)
    monkeypatch.setattr(event_views, "promote_on_invitation_match", promote_mock)
    monkeypatch.setattr(event_views.messages, "info", info_mock)
    monkeypatch.setattr(event_views, "reverse", lambda name: "/orga/event/")

    res = view.post()

    assert res.status_code == 302
    assert res["Location"] == "/orga/event/"
    accept_mock.assert_called_once_with(view.invitation, user=user)
    promote_mock.assert_called_once_with(user, "x@example.com")
    info_mock.assert_called_once()


def test_v2_334_c2_branch_false_anonymous(monkeypatch):
    """Nhánh C2: L555→L560 (Sai) - not self.request.user.is_anonymous là False."""
    view = InvitationView()
    view.request = SimpleNamespace(user=SimpleNamespace(is_anonymous=True))
    super_mock = MagicMock(return_value="SUPER_POST")
    monkeypatch.setattr(InvitationView.__mro__[1], "post", super_mock, raising=False)

    assert view.post("a", b=1) == "SUPER_POST"
    super_mock.assert_called_once_with("a", b=1)
