"""V2-040 (User.get_events_with_any_permission) — Bộ test Phân hoạch.

Biến đầu vào được kiểm thử: `self.teams` (khi đã prefetch `"teams"`), `self.is_administrator`, `"teams"` trong `self._prefetched_objects_cache` (không kiểm thử biến cục bộ trong thân hàm).
Phương pháp: Phân hoạch tương đương yếu (Weak Robust ECT) kết hợp giá trị chuẩn Norm (đại diện giữa vùng, tránh biên; mỗi vùng hợp lệ >= 1 lần; mỗi vùng không hợp lệ test riêng với biến khác = Norm).
"""

# V2-040 (User.get_events_with_any_permission) — Bộ test Phân hoạch
from types import SimpleNamespace

import pytest

from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

pytestmark = pytest.mark.unit


def _make_team(*, all_events=False, org_events=(), limit_events=()):
    return SimpleNamespace(
        all_events=all_events,
        organiser=SimpleNamespace(events=SimpleNamespace(all=lambda: list(org_events))),
        limit_events=SimpleNamespace(all=lambda: list(limit_events)),
    )


def test_V2_040_BB_01_administrator_returns_all(monkeypatch):
    sentinel = ["ALL_EVENTS"]
    monkeypatch.setattr(user_mod.Event, "objects", SimpleNamespace(all=lambda: sentinel))
    u = SimpleNamespace(is_administrator=True)
    assert User.get_events_with_any_permission(u) is sentinel


def test_V2_040_BB_02_non_admin_without_prefetch_queries_db(monkeypatch):
    captured = {}

    def _filter(q_obj):
        captured["q"] = q_obj
        return ["FILTERED_EVENTS"]

    monkeypatch.setattr(user_mod.Event, "objects", SimpleNamespace(filter=_filter))
    teams = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(values_list=lambda *a, **k: [10]),
        values_list=lambda *a, **k: [20],
    )
    u = SimpleNamespace(is_administrator=False, teams=teams)
    res = User.get_events_with_any_permission(u)
    assert res == ["FILTERED_EVENTS"]
    assert "q" in captured


def test_V2_040_BB_03_prefetched_empty_teams():
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": []},
        teams=SimpleNamespace(all=lambda: []),
    )
    assert list(User.get_events_with_any_permission(u)) == []


def test_V2_040_BB_04_prefetched_all_events_team():
    ev1, ev2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    t = _make_team(all_events=True, org_events=[ev1, ev2])
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": [t]},
        teams=SimpleNamespace(all=lambda: [t]),
    )
    assert list(User.get_events_with_any_permission(u)) == [ev1, ev2]


def test_V2_040_BB_05_prefetched_limit_events_team():
    ev3 = SimpleNamespace(pk=3)
    t = _make_team(all_events=False, limit_events=[ev3])
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": [t]},
        teams=SimpleNamespace(all=lambda: [t]),
    )
    assert list(User.get_events_with_any_permission(u)) == [ev3]


def test_V2_040_BB_06_prefetched_mixed_teams_deduplicated():
    ev1, ev2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    t1 = _make_team(all_events=True, org_events=[ev1])
    t2 = _make_team(all_events=False, limit_events=[ev1, ev2])
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": [t1, t2]},
        teams=SimpleNamespace(all=lambda: [t1, t2]),
    )
    assert list(User.get_events_with_any_permission(u)) == [ev1, ev2]
