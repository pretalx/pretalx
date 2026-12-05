# V2-295 · `Team.events` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/models/organiser.py` (dòng 192–196)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_295_Team_events.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.all_events` | P1: `True` → trả về `self.organiser.events.all()`; P2: `False` → trả về `self.limit_events.all()` | không có | không có biên số (`bool` không có biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-295-BB-01 | self.all_events: P1 | `team.all_events = True`; `team.organiser.events.all()` trả về `org_qs`; `team.limit_events.all()` trả về `lim_qs` | `Team.events.func(team)` | Trả về `org_qs`; `organiser.events.all()` được gọi 1 lần; `limit_events.all()` không được gọi | Đúng như kết quả mong đợi | Pass |
| V2-295-BB-02 | self.all_events: P2 | `team.all_events = False`; `team.organiser.events.all()` trả về `org_qs`; `team.limit_events.all()` trả về `lim_qs` | `Team.events.func(team)` | Trả về `lim_qs`; `limit_events.all()` được gọi 1 lần; `organiser.events.all()` không được gọi | Đúng như kết quả mong đợi | Pass |
