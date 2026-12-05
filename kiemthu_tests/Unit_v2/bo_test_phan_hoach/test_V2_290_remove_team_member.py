# Biến đầu vào được kiểm thử: `member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`), `team`, `member`, `actor`
# Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm)
"""V2-290 · remove_team_member — Bộ test Phân hoạch (Black-box)."""

from types import SimpleNamespace
from unittest.mock import MagicMock, call

from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import remove_team_member


def _make_actors(tokens):
    active_qs = MagicMock()
    active_qs.filter.return_value = tokens
    api_tokens = MagicMock()
    api_tokens.active.return_value = active_qs

    team = SimpleNamespace(
        members=MagicMock(),
        log_action=MagicMock(),
        events=[SimpleNamespace(pk=1)],
    )
    member = SimpleNamespace(
        code="USR001",
        email="member@example.com",
        get_display_name=lambda: "Alice",
        api_tokens=api_tokens,
    )
    actor = SimpleNamespace(code="ACT001")
    return team, member, actor


def test_V2_290_BB_01_remove_member_without_tokens(monkeypatch):
    """V2-290-BB-01: 0 token khớp -> xóa thành viên, ghi log, không cập nhật token."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    team, member, actor = _make_actors([])

    result = remove_team_member(team=team, member=member, actor=actor)

    assert result is None
    team.members.remove.assert_called_once_with(member)
    team.log_action.assert_called_once_with(
        "pretalx.team.remove_member",
        person=actor,
        orga=True,
        data={"code": "USR001", "name": "Alice", "email": "member@example.com"},
    )
    update_mock.assert_not_called()


def test_V2_290_BB_02_remove_member_with_tokens(monkeypatch):
    """V2-290-BB-02: có token khớp -> gọi update_token_events cho từng token."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1, t2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    team, member, actor = _make_actors([t1, t2])

    result = remove_team_member(team=team, member=member, actor=actor)

    assert result is None
    team.members.remove.assert_called_once_with(member)
    team.log_action.assert_called_once()
    assert update_mock.call_args_list == [call(t1), call(t2)]
