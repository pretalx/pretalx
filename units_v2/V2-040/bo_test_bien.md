# V2-040 · `User.get_events_with_any_permission` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 289–311)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_040_User_get_events_with_any_permission.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-040-BB-07 | Biên | `len(teams) = 0` (min) | `_prefetched_objects_cache = {"teams": []}`, `teams = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-08 | Cận biên | `len(teams) = 1`, `len(organiser.events) = 0` | 1 team `all_events=True`, `organiser.events = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-09 | Cận biên | `len(teams) = 1`, `len(organiser.events) = 1` | 1 team `all_events=True`, `organiser.events = [ev1]` | `get_events_with_any_permission()` | `list(result) == [ev1]` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-10 | Biên | `len(teams) = 1`, `len(limit_events) = 0` | 1 team `all_events=False`, `limit_events = []` | `get_events_with_any_permission()` | `list(result) == []` | Đúng như kết quả mong đợi | Pass |
| V2-040-BB-11 | Cận biên | `len(teams) = 1`, `len(limit_events) = 1` | 1 team `all_events=False`, `limit_events = [ev1]` | `get_events_with_any_permission()` | `list(result) == [ev1]` | Đúng như kết quả mong đợi | Pass |
