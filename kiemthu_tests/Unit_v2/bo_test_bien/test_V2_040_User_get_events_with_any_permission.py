"""V2-040 (User.get_events_with_any_permission) — Bộ test Biên & Cận biên mạnh.

Biến đầu vào được kiểm thử: `self.teams` (khi đã prefetch `"teams"`) (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Biên mạnh (Robust BVA: {B - ε, B, B + ε}) kết hợp Phân hoạch yếu theo nguyên tắc One-Factor-at-a-Time (OFAT: chỉ thay đổi 1 biến vào biên/cận biên, các biến đầu vào khác giữ giá trị Norm).
"""

# V2-040 (User.get_events_with_any_permission) — Bộ test Biên & Cận biên
from types import SimpleNamespace

import pytest

from pretalx.person.models.user import User

pytestmark = pytest.mark.unit


def _make_user_prefetched(teams):
    return SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": list(teams)},
        teams=SimpleNamespace(all=lambda: list(teams)),
    )


def _make_team(*, all_events=False, org_events=(), limit_events=()):
    return SimpleNamespace(
        all_events=all_events,
        organiser=SimpleNamespace(events=SimpleNamespace(all=lambda: list(org_events))),
        limit_events=SimpleNamespace(all=lambda: list(limit_events)),
    )


def test_V2_040_BB_07_zero_teams():
    u = _make_user_prefetched([])
    assert list(User.get_events_with_any_permission(u)) == []


def test_V2_040_BB_08_one_all_events_team_zero_events():
    u = _make_user_prefetched([_make_team(all_events=True, org_events=[])])
    assert list(User.get_events_with_any_permission(u)) == []


def test_V2_040_BB_09_one_all_events_team_one_event():
    ev1 = SimpleNamespace(pk=1)
    u = _make_user_prefetched([_make_team(all_events=True, org_events=[ev1])])
    assert list(User.get_events_with_any_permission(u)) == [ev1]


def test_V2_040_BB_10_one_limit_events_team_zero_events():
    u = _make_user_prefetched([_make_team(all_events=False, limit_events=[])])
    assert list(User.get_events_with_any_permission(u)) == []


def test_V2_040_BB_11_one_limit_events_team_one_event():
    ev1 = SimpleNamespace(pk=1)
    u = _make_user_prefetched([_make_team(all_events=False, limit_events=[ev1])])
    assert list(User.get_events_with_any_permission(u)) == [ev1]
