# U385 · `User.get_initials` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 204–205)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U385_User_get_initials.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số từ trong display name | P1: 1 từ; P2: 2 từ; P3: >2 từ (lấy 2) | P4: name rỗng → 'Unnamed user' | 1, 2, 3 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U385-BB-01 | số từ trong display name: P1 | user.name='émile' | get_initials() | 'É' | Đúng như kết quả mong đợi | Pass |
| U385-BB-02 | số từ trong display name: P4 | user.name='' | get_initials() | 'UU' (từ 'Unnamed user') | Đúng như kết quả mong đợi | Pass |
