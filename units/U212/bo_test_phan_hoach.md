# U212 · `user_teams_in_organiser` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/queries/team.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U212_user_teams_in_organiser.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user.cached_teams | P1: rỗng; P2: có team thuộc organiser; P3: chỉ có team organiser khác | - | số team: 0, 1, 2 |
| filters (**kwargs) | P1: không có filter; P2: filter khớp; P3: filter không khớp | P4: tên field không tồn tại → AttributeError | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U212-BB-01 | user.cached_teams: P2; filters (**kwargs): P1 | user có team T1 (organiser O), T2 (organiser O2) | organiser=O | [T1] | Đúng như kết quả mong đợi | Pass |
| U212-BB-02 | user.cached_teams: P2; filters (**kwargs): P2 | T1(O, can_change_teams=True), T3(O, can_change_teams=False) | organiser=O, can_change_teams=True | [T1] | Đúng như kết quả mong đợi | Pass |
| U212-BB-03 | user.cached_teams: P3; filters (**kwargs): P3 | user chỉ có T2(O2, can_change_teams=False) | organiser=O, can_change_teams=True | [] | Đúng như kết quả mong đợi | Pass |
| U212-BB-04 | user.cached_teams: P1; filters (**kwargs): P2 | user không thuộc team nào | organiser=O, can_change_teams=True | [] | Đúng như kết quả mong đợi | Pass |
| U212-BB-05 | user.cached_teams: P2; filters (**kwargs): P4 | T1 thuộc O | organiser=O, khong_co=True | AttributeError (Team không có thuộc tính 'khong_co') | Đúng như kết quả mong đợi | Pass |
