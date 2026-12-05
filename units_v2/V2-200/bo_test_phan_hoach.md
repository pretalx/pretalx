# U400 · `can_view_reviewer_names` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 122–129)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U400_can_view_reviewer_names.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [user, obj] → event.active_review_phase | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| Input [user, obj] → phase.can_see_reviewer_names | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U400-BB-01 | active_review_phase: P1 | không phase active | (user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U400-BB-02 | active_review_phase: P2; can_see_reviewer_names: P1 | phase can_see_reviewer_names=True | (user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U400-BB-03 | active_review_phase: P2; can_see_reviewer_names: P2 | can_see_reviewer_names=False | (user, submission) | False | Đúng như kết quả mong đợi | Pass |
