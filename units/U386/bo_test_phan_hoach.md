# U386 · `active_schedule_pks` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/room.py` (dòng 35–39)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U386_active_schedule_pks.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event.current_schedule | P1: None; P2: có |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U386-BB-01 | current: P1 | Event chỉ có WIP (pk 10) | active_schedule_pks(event) | [10] | Đúng như kết quả mong đợi | Pass |
| U386-BB-02 | current: P2 | WIP pk 10, current pk 9 | active_schedule_pks(event) | [10, 9] | Đúng như kết quả mong đợi | Pass |
