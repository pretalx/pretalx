# V2-040 (User.get_events_with_any_permission) — Bộ test Hộp trắng (C2)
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


def test_c2_L290_true_admin(monkeypatch):
    """Phủ nhánh: L290->L291 (Đúng)."""
    sentinel = object()
    monkeypatch.setattr(user_mod.Event, "objects", SimpleNamespace(all=lambda: sentinel))
    u = SimpleNamespace(is_administrator=True)
    assert User.get_events_with_any_permission(u) is sentinel


def test_c2_L290_false_L293_false_db_query(monkeypatch):
    """Phủ nhánh: L290->L293 (Sai), L293->L304 (Sai)."""
    sentinel = object()
    monkeypatch.setattr(user_mod.Event, "objects", SimpleNamespace(filter=lambda q: sentinel))
    teams = SimpleNamespace(
        filter=lambda **kw: SimpleNamespace(values_list=lambda *a, **k: [1]),
        values_list=lambda *a, **k: [2],
    )
    u = SimpleNamespace(is_administrator=False, teams=teams)
    assert User.get_events_with_any_permission(u) is sentinel


def test_c2_L293_true_L295_exit_zero_teams():
    """Phủ nhánh: L293->L294 (Đúng), L295->L302 (thoát vòng lặp 0 lần)."""
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": []},
        teams=SimpleNamespace(all=lambda: []),
    )
    assert list(User.get_events_with_any_permission(u)) == []


def test_c2_L295_loop_L296_true_and_false_inner_loops_0_and_1():
    """Phủ nhánh: L295->L296 (lặp), L296->L297 (Đúng), L296->L300 (Sai),
    L297->L298 (lặp), L297->L295 (thoát 0 và >0 lần),
    L300->L301 (lặp), L300->L295 (thoát 0 và >0 lần)."""
    ev1, ev2 = SimpleNamespace(pk=1), SimpleNamespace(pk=2)
    teams = [
        _make_team(all_events=True, org_events=[]),
        _make_team(all_events=True, org_events=[ev1]),
        _make_team(all_events=False, limit_events=[]),
        _make_team(all_events=False, limit_events=[ev2]),
    ]
    u = SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": teams},
        teams=SimpleNamespace(all=lambda: teams),
    )
    assert list(User.get_events_with_any_permission(u)) == [ev1, ev2]
