# Câu trả lời AI — Bước 3: Thiết kế Bộ Test Hộp trắng C2 `V2-066` (`User.get_permissions_for_event`)

> Phản hồi cho [prompt_hop_trang.md](./prompt_hop_trang.md) · Mục tiêu: 100% độ phủ nhánh C2 dựa trên [cfg.txt](./cfg.txt).

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_066_User_get_permissions_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-066-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 12 → EXIT` | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) |
| P2 | V2-066-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 6 → 12 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 9 → 11 → 6 → 12 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) |
| P3 | V2-066-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 6 → 12 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 9 → 10 → 6 → 12 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) |
| P4 | V2-066-WB-04 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-066-WB-01 | P1 | `test_get_permissions_for_event_administrator_with_no_teams` | event = SimpleNamespace(pk=2, organiser_id=10); user = _make_user(is_admin=True, event_permission_cache={2: {'other': 'value'}}); perms = user.get_permissions_for_event(event) | assert perms == {'can_create_events', 'can_change_teams', 'can_change_organiser_settings', 'can_change_event_…; assert user.event_permission_cache[2] == {'permissions': perms, 'reviewer_team_pks': set()} | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) | Pass |
| V2-066-WB-02 | P2 | `test_get_permissions_for_event_combines_matching_teams_and_track_restrictions` | event = SimpleNamespace(pk=5, organiser_id=10); teams = [_make_team(pk=1, organiser_id=99, permission_set={'wrong_org'}, all_events=True)…; user = _make_user(is_admin=False, teams=teams) (+1 thiết lập) | assert perms == {'can_change_submissions', 'is_reviewer'}; assert user.event_permission_cache[5]['reviewer_team_pks'] == {4} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) | Pass |
| V2-066-WB-03 | P3 | `test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks` | event = SimpleNamespace(pk=5, organiser_id=10); teams = [_make_team(pk=10, organiser_id=10, permission_set={'is_reviewer'}, all_events=Tr…; user = _make_user(is_admin=False, teams=teams) (+1 thiết lập) | assert perms == {'is_reviewer', 'can_view_submissions'}; assert user.event_permission_cache[5]['reviewer_team_pks'] == {'__all__'} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) | Pass |
| V2-066-WB-04 | P4 | `test_get_permissions_for_event_returns_cached_permissions` | event = SimpleNamespace(pk=1, organiser_id=10); user = _make_user(event_permission_cache={1: {'permissions': {'cached_perm'}}}) | assert user.get_permissions_for_event(event) == {'cached_perm'} | L337→L338 (Đúng) | Pass |

## 3. File test Pytest Hộp trắng C2 (`kiemthu_tests/Unit_v2/bo_test_c2/test_V2_066_User_get_permissions_for_event.py`)

```python
# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_066_User_get_permissions_for_event.py
# U080 (User.get_permissions_for_event) — Bộ test Hộp trắng (C2)
from types import SimpleNamespace
import pytest
from django.core.exceptions import ValidationError
from pretalx.person.models.user import User, validate_username


pytestmark = pytest.mark.unit

def _make_user(*, is_admin=False, teams=None, event_permission_cache=None):
    user = User.__new__(User)
    user.is_administrator = is_admin
    user.__dict__["cached_teams"] = list(teams or [])
    user.__dict__["event_permission_cache"] = (
        dict(event_permission_cache) if event_permission_cache is not None else {}
    )
    return user

def _make_team(
    *,
    pk,
    organiser_id,
    permission_set,
    all_events=False,
    limit_event_pks=(),
    is_reviewer=False,
    limit_track_pks=(),
):
    return SimpleNamespace(
        pk=pk,
        organiser_id=organiser_id,
        permission_set=set(permission_set),
        all_events=all_events,
        limit_event_pks=set(limit_event_pks),
        is_reviewer=is_reviewer,
        limit_track_pks=set(limit_track_pks),
    )


def test_get_permissions_for_event_returns_cached_permissions():
    event = SimpleNamespace(pk=1, organiser_id=10)
    user = _make_user(
        event_permission_cache={1: {"permissions": {"cached_perm"}}},
    )

    assert user.get_permissions_for_event(event) == {"cached_perm"}


def test_get_permissions_for_event_administrator_with_no_teams():
    event = SimpleNamespace(pk=2, organiser_id=10)
    user = _make_user(
        is_admin=True,
        event_permission_cache={2: {"other": "value"}},
    )

    perms = user.get_permissions_for_event(event)

    assert perms == {
        "can_create_events",
        "can_change_teams",
        "can_change_organiser_settings",
        "can_change_event_settings",
        "can_change_submissions",
    }
    assert user.event_permission_cache[2] == {
        "permissions": perms,
        "reviewer_team_pks": set(),
    }


def test_get_permissions_for_event_combines_matching_teams_and_track_restrictions():
    event = SimpleNamespace(pk=5, organiser_id=10)
    teams = [
        _make_team(
            pk=1,
            organiser_id=99,
            permission_set={"wrong_org"},
            all_events=True,
        ),
        _make_team(
            pk=2,
            organiser_id=10,
            permission_set={"wrong_event"},
            all_events=False,
            limit_event_pks={6},
        ),
        _make_team(
            pk=3,
            organiser_id=10,
            permission_set={"can_change_submissions"},
            all_events=True,
            is_reviewer=False,
        ),
        _make_team(
            pk=4,
            organiser_id=10,
            permission_set={"is_reviewer"},
            all_events=False,
            limit_event_pks={5},
            is_reviewer=True,
            limit_track_pks={101},
        ),
    ]
    user = _make_user(is_admin=False, teams=teams)

    perms = user.get_permissions_for_event(event)

    assert perms == {"can_change_submissions", "is_reviewer"}
    assert user.event_permission_cache[5]["reviewer_team_pks"] == {4}


def test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks():
    event = SimpleNamespace(pk=5, organiser_id=10)
    teams = [
        _make_team(
            pk=10,
            organiser_id=10,
            permission_set={"is_reviewer"},
            all_events=True,
            is_reviewer=True,
            limit_track_pks=set(),
        ),
        _make_team(
            pk=11,
            organiser_id=10,
            permission_set={"can_view_submissions"},
            all_events=True,
            is_reviewer=True,
            limit_track_pks={202},
        ),
    ]
    user = _make_user(is_admin=False, teams=teams)

    perms = user.get_permissions_for_event(event)

    assert perms == {"is_reviewer", "can_view_submissions"}
    assert user.event_permission_cache[5]["reviewer_team_pks"] == {"__all__"}
```
