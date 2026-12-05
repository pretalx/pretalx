# U181 · `FeedbackViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/feedback.py` (dòng 72–91)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U181_FeedbackViewSet_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.user | P1: đã đăng nhập | P2: anonymous | không có biên số – chỉ phân hoạch |
| expand (?expand=) | P1: rỗng; P2: submission; P3: speaker; P4: submission.track/submission.submission_type; P5: giá trị lạ |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U181-BB-01 | user: P1; expand: P1 | Event E có 2 feedback; event khác có 1 feedback | user orga, không expand | Queryset gồm đúng 2 feedback của E; select_related talk, talk__event, speaker | Đúng như kết quả mong đợi | Pass |
| U181-BB-02 | user: P1; expand: P2 | như trên | ?expand=submission | select_related có talk__submission_type, talk__track | Đúng như kết quả mong đợi | Pass |
| U181-BB-03 | user: P1; expand: P3 | như trên | ?expand=speaker | select_related có speaker__user, speaker__profile_picture | Đúng như kết quả mong đợi | Pass |
| U181-BB-04 | user: P1; expand: P4 | như trên | ?expand=submission.track,submission.submission_type | select_related có talk__track, talk__submission_type | Đúng như kết quả mong đợi | Pass |
| U181-BB-05 | user: P1; expand: P5 | như trên | ?expand=foo | Chỉ select_related cơ bản; kết quả 2 feedback | Đúng như kết quả mong đợi | Pass |
| U181-BB-06 | user: P2 | Event có feedback | request anonymous | Trả về Feedback.objects.none() (rỗng) | Đúng như kết quả mong đợi | Pass |
