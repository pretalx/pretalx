"""V2-290 (remove_team_member) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): member.api_tokens (tập token hoạt động khớp bộ lọc), `member.api_tokens` (tập token hoạt động khớp `all_events=True` hoặc `limit_events__in=team.events`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): team, member, actor, `team`, `member`, `actor`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
from unittest.mock import MagicMock, call
from pretalx.event.domain import team as team_domain
from pretalx.event.domain.team import remove_team_member

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_actors_bva(tokens):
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
    team, member, actor = _make_actors_bva([])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_not_called()

def test_V2_290_BB_04_near_boundary_one_token(monkeypatch):
    """V2-290-BB-04 (Cận biên): 1 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1 = SimpleNamespace(pk=11)
    team, member, actor = _make_actors_bva([t1])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    update_mock.assert_called_once_with(t1)

def test_V2_290_BB_05_near_boundary_two_tokens(monkeypatch):
    """V2-290-BB-05 (Cận biên): 2 token khớp."""
    update_mock = MagicMock()
    monkeypatch.setattr(team_domain, "update_token_events", update_mock)
    t1, t2 = SimpleNamespace(pk=21), SimpleNamespace(pk=22)
    team, member, actor = _make_actors_bva([t1, t2])

    assert remove_team_member(team=team, member=member, actor=actor) is None
    assert update_mock.call_args_list == [call(t1), call(t2)]
