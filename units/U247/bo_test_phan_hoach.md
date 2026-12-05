# U247 · `ReviewTable.get_can_see_all_reviews` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 712–715)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U247_ReviewTable_get_can_see_all_reviews.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event | P1: Event | P2: None | không có biên số – chỉ phân hoạch |
| user | P1: user đã lưu | P2: None; P3: pk None | không có biên số – chỉ phân hoạch |
| quyền submission.list_all_review | P1: có -> True; P2: không -> False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U247-BB-01 | event: P1; user: P1; quyền submission.list_all_review: P1 | user đã lưu có submission.list_all_review trên event | ReviewTable.get_can_see_all_reviews(event, user) | True | Đúng như kết quả mong đợi | Pass |
| U247-BB-02 | quyền submission.list_all_review: P2 | reviewer đã lưu không có quyền xem tất cả review | get_can_see_all_reviews(event, user) | False | Đúng như kết quả mong đợi | Pass |
| U247-BB-03 | event: P2 | - | get_can_see_all_reviews(None, orga) | False | Đúng như kết quả mong đợi | Pass |
| U247-BB-04 | user: P2 | - | get_can_see_all_reviews(event, None) | False | Đúng như kết quả mong đợi | Pass |
| U247-BB-05 | user: P3 | User() chưa lưu | get_can_see_all_reviews(event, user) | False (không gọi has_perm) | Đúng như kết quả mong đợi | Pass |
