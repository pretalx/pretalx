"""V2-040 (User.get_events_with_any_permission) — Bộ test Hộp đen hợp nhất (Weak ECT + Robust BVA).

Phạm vi kiểm thử (chỉ kiểm thử biến đầu vào truyền vào, KHÔNG kiểm thử biến cục bộ):
  - Biến xét biên mạnh {min-, min, min+, nom, max-, max, max+} (OFAT): self.teams (khi đã prefetch 'teams'), `self.teams` (khi đã prefetch `"teams"`)
  - Biến phân hoạch tương đương (giữ tại nom khi xét biên): self.is_administrator, 'teams' trong self._prefetched_objects_cache, `"teams"` trong `self._prefetched_objects_cache`
Phương pháp: Giáo trình Kiểm thử phần mềm (Chương 5) — Phân hoạch lớp tương đương yếu (5.3.2.1)
kết hợp Kiểm thử giá trị biên mạnh (5.2.2.1, Hình 5.4, nguyên tắc OFAT quanh nom). Không cấy lỗi.
"""

from types import SimpleNamespace
import pytest
from pretalx.person.models import user as user_mod
from pretalx.person.models.user import User

# === PHẦN 1: PHÂN HOẠCH LỚP TƯƠNG ĐƯƠNG YẾU (WEAK ECT) ===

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

# === PHẦN 2: BIÊN MẠNH & CẬN BIÊN (ROBUST BVA - OFAT) ===

def _make_user_prefetched(teams):
    return SimpleNamespace(
        is_administrator=False,
        _prefetched_objects_cache={"teams": list(teams)},
        teams=SimpleNamespace(all=lambda: list(teams)),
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
