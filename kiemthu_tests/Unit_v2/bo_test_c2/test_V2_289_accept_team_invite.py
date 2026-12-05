"""V2-289 · accept_team_invite — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import accept_team_invite


def _patch_invite_objects(monkeypatch, first_result):
    qs = MagicMock()
    qs.select_for_update.return_value = qs
    qs.with_team.return_value = qs
    qs.filter.return_value = qs
    qs.first.return_value = first_result
    monkeypatch.setattr(team_domain.TeamInvite, "objects", qs)
    return qs


def test_V2_289_C2_branch_L77_true_invite_is_none(monkeypatch):
    """Nhánh C2 #1: L77→L78 (Đúng: invite is None -> return sớm)."""
    _patch_invite_objects(monkeypatch, None)
    invite = SimpleNamespace(pk=1, delete=MagicMock())
    user = SimpleNamespace(pk=10)

    assert accept_team_invite.__wrapped__(invite, user=user) is None
    invite.delete.assert_not_called()


def test_V2_289_C2_branch_L77_false_invite_exists(monkeypatch):
    """Nhánh C2 #2: L77→L79 (Sai: invite tồn tại -> add, save, log_action, delete)."""
    team = SimpleNamespace(
        members=MagicMock(),
        save=MagicMock(),
        organiser=SimpleNamespace(log_action=MagicMock()),
    )
    locked_invite = SimpleNamespace(pk=2, team=team, delete=MagicMock())
    _patch_invite_objects(monkeypatch, locked_invite)
    user = SimpleNamespace(pk=20)

    assert accept_team_invite.__wrapped__(SimpleNamespace(pk=2), user=user) is None
    team.members.add.assert_called_once_with(user)
    team.save.assert_called_once_with()
    team.organiser.log_action.assert_called_once_with(
        "pretalx.invite.orga.accept", person=user, orga=True
    )
    locked_invite.delete.assert_called_once_with()
