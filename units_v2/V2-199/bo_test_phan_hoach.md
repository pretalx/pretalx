# U398 · `reviewer_can_create_tags` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/rules.py` (dòng 14–21)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U398_reviewer_can_create_tags.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [user, obj] → event.active_review_phase | P1: None; P2: có | - | không có biên số – chỉ phân hoạch |
| Input [user, obj] → phase.can_tag_submissions | P1: 'create_tags'; P2: 'use_tags' / 'never' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U398-BB-01 | active_review_phase: P1 | event không phase active | reviewer_can_create_tags(user, submission) | False | Đúng như kết quả mong đợi | Pass |
| U398-BB-02 | active_review_phase: P2; can_tag_submissions: P1 | phase can_tag_submissions='create_tags' | (user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U398-BB-03 | active_review_phase: P2; can_tag_submissions: P2 | can_tag_submissions='use_tags' | (user, submission) | False | Đúng như kết quả mong đợi | Pass |
