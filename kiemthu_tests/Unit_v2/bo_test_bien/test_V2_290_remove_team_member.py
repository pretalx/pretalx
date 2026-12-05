# Biến đầu vào được kiểm thử: `member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)
# Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm)
"""V2-290 · remove_team_member — Bộ test Giá trị biên & Cận biên (BVA)."""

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
        code="USR002",
        email="bva@example.com",
        get_display_name=lambda: "Bob",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="ACT002")
    return team, member, actor


def test_V2_290_BB_03_boundary_zero_tokens(monkeypatch):
    """V2-290-BB-03 (Biên): 0 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors([])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_not_called()


def test_V2_290_BB_04_near_boundary_one_token(monkeypatch):
    """V2-290-BB-04 (Cận biên): 1 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1 = SimpleNamespace(pk=11)
    team, member, actor = _make_actors([t1])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_called_once_with(t1)


def test_V2_290_BB_05_near_boundary_two_tokens(monkeypatch):
    """V2-290-BB-05 (Cận biên): 2 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1, t2 = SimpleNamespace(pk=21), SimpleNamespace(pk=22)
    team, member, actor = _make_actors([t1, t2])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    assert update_mock.call_args_list == [call(t1), call(t2)]
