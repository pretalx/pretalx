# U283 · `can_change_any_organiser_settings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/rules.py` (dòng 67–70)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U283_can_change_any_organiser_settings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user.is_administrator | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| user.cached_teams | P1: rỗng; P2: có team can_change_organiser_settings=True; P3: chỉ team =False | - | số team có quyền: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U283-BB-01 | user.is_administrator: P1; user.cached_teams: P1 | user.is_administrator=True, không team | user, obj=None | True | Đúng như kết quả mong đợi | Pass |
| U283-BB-02 | user.is_administrator: P2; user.cached_teams: P2 | admin=False; team A(can_change_organiser_settings=False), B(=True) | user, obj | True | Đúng như kết quả mong đợi | Pass |
| U283-BB-03 | user.is_administrator: P2; user.cached_teams: P3 | admin=False; chỉ team A(can_change_organiser_settings=False) | user, obj | False | Đúng như kết quả mong đợi | Pass |
