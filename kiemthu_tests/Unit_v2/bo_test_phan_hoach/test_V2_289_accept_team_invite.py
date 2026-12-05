# Biến đầu vào được kiểm thử: `invite`, `user`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-289 · accept_team_invite — Bộ test Phân hoạch (Black-box)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import accept_team_invite


def _patch_invite_queryset(monkeypatch, locked_invite):
    qs = MagicMock()
    qs.select_for_update.return_value = qs
    qs.with_team.return_value = qs
    qs.filter.return_value = qs
    qs.first.return_value = locked_invite
    monkeypatch.setattr(team_domain.TeamInvite, "objects", qs)
    return qs


def test_V2_289_BB_01_accept_existing_invite(monkeypatch):
    """V2-289-BB-01: invite tồn tại trong CSDL -> thêm user, lưu team, ghi log, xóa invite."""
    team = SimpleNamespace(
        members=MagicMock(),
        save=MagicMock(),
        organiser=SimpleNamespace(log_action=MagicMock()),
    )
    locked_invite = SimpleNamespace(pk=10, team=team, delete=MagicMock())
    qs = _patch_invite_queryset(monkeypatch, locked_invite)

    user = SimpleNamespace(pk=1, email="member@example.com")
    result = accept_team_invite.__wrapped__(SimpleNamespace(pk=10), user=user)

    assert result is None
    qs.select_for_update.assert_called_once_with(of=("self",))
    qs.with_team.assert_called_once_with()
    qs.filter.assert_called_once_with(pk=10)
    team.members.add.assert_called_once_with(user)
    team.save.assert_called_once_with()
    team.organiser.log_action.assert_called_once_with(
        "pretalx.invite.orga.accept", person=user, orga=True
    )
    locked_invite.delete.assert_called_once_with()


def test_V2_289_BB_02_accept_missing_invite_noop(monkeypatch):
    """V2-289-BB-02: invite không còn tồn tại (first() is None) -> thoát sớm."""
    qs = _patch_invite_queryset(monkeypatch, None)
    input_invite = SimpleNamespace(pk=99, delete=MagicMock())
    user = SimpleNamespace(pk=2, email="other@example.com")

    result = accept_team_invite.__wrapped__(input_invite, user=user)

    assert result is None
    qs.filter.assert_called_once_with(pk=99)
    input_invite.delete.assert_not_called()
