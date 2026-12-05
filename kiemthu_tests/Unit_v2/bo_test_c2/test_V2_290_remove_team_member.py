"""V2-290 · remove_team_member — Bộ test Hộp trắng C2 (100% nhánh)."""

from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import remove_team_member


def _make_actors(tokens):
    active_qs = MagicMock()
    active_qs.filter.return_value = tokens
    api_tokens = MagicMock()
    api_tokens.active.return_value = active_qs
    team = SimpleNamespace(members=MagicMock(), log_action=MagicMock(), events=[])
    member = SimpleNamespace(
        code="C2U",
        email="c2@example.com",
        get_display_name=lambda: "C2 User",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="C2A")
    return team, member, actor


def test_V2_290_C2_loop_zero_times(monkeypatch):
    """Nhánh C2 #2: L111→thoát hàm (vòng lặp 0 lần)."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors([])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_not_called()


def test_V2_290_C2_loop_one_and_multiple_times(monkeypatch):
    """Nhánh C2 #1: L111→L114 (vòng lặp 1 lần và 2 lần)."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)

    t1 = SimpleNamespace(pk=1)
    team1, member1, actor1 = _make_actors([t1])
    remove_team_member(team=team1, member=member1, actor=actor1)
    update_mock.assert_called_once_with(t1)

    update_mock.reset_mock()
    t2, t3 = SimpleNamespace(pk=2), SimpleNamespace(pk=3)
    team2, member2, actor2 = _make_actors([t2, t3])
    remove_team_member(team=team2, member=member2, actor=actor2)
    assert update_mock.call_args_list == [call(t2), call(t3)]
