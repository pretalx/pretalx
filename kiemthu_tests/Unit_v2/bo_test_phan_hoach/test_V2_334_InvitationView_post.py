"""V2-334 (InvitationView.post) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.request.user.is_anonymous` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-334 (InvitationView.post) — Bộ test Phân hoạch (Equivalence Partitioning)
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
