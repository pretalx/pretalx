# U251 · `is_only_reviewer` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/rules.py` (dòng 29–35)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U251_is_only_reviewer.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| user | P1: đăng nhập | P2: None; P3: anonymous | không có biên số – chỉ phân hoạch |
| Input [user, obj] → permissions | P1: có is_reviewer, không can_change_submissions; P2: có cả hai; P3: không is_reviewer | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U251-BB-01 | user: P1; permissions: P1 | user thuộc team chỉ review (có is_reviewer, không can_change_submissions) | is_only_reviewer(user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U251-BB-02 | user: P1; permissions: P2 | user có team review + team orga can_change_submissions | is_only_reviewer(user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U251-BB-03 | user: P1; permissions: P3 | user đăng nhập không có quyền reviewer | is_only_reviewer(user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U251-BB-04 | user: P2 | - | is_only_reviewer(None, submission) | False | Đúng như kết quả mong đợi | Pass |
| U251-BB-05 | user: P3 | - | is_only_reviewer(AnonymousUser, submission) | False | Đúng như kết quả mong đợi | Pass |
