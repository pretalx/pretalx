# U086 · `ReviewViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/review.py` (dòng 109–161)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U086_ReviewViewSet_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event / user | P1: có event và user đăng nhập | P2: event None; P3: anonymous | không có biên số – chỉ phân hoạch |
| visible_submissions | P1: submission review thuộc tập được xem; P2: không thuộc |  | không có biên số – chỉ phân hoạch |
| Input [self] → expand (chuỗi) | P1: rỗng; P2: phần tử bắt đầu 'submission' (sau strip); P3: scores.category; P4: submission.speakers; P5: submission.track/submission_type/user; P6: submission.tags/assigned_reviewers |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U086-BB-01 | event_user: P1; visible: P1; expand: P1 | Event E có review r2,r1 (pk r1<r2); event khác có r3; user orga | GET /reviews/ | Trả về [r1, r2] theo pk; có annotate điểm (with_scores); không có r3 | Đúng như kết quả mong đợi | Pass |
| U086-BB-02 | event_user: P1; visible: P2; expand: P2 | Reviewer bị ẩn submission X (vd conflict); có review của submission Y được xem | GET /reviews/?expand= submission | Review của X không có trong kết quả; select_related có submission__submission_type, submission__track; prefetch submission__resources (strip khoảng trắng) | Đúng như kết quả mong đợi | Pass |
| U086-BB-03 | visible: P1; expand: P3 | như TC1 | ?expand=scores.category | prefetch 'scores__category__limit_tracks' | Đúng như kết quả mong đợi | Pass |
| U086-BB-04 | visible: P1; expand: P4 | như TC1 | ?expand=submission.speakers | prefetch Prefetch('submission__speakers__submissions', visible_submissions) và 'submission__speakers__user' | Đúng như kết quả mong đợi | Pass |
| U086-BB-05 | visible: P1; expand: P5 | như TC1 | ?expand=submission.track,user | select_related có submission__track, user | Đúng như kết quả mong đợi | Pass |
| U086-BB-06 | visible: P1; expand: P6 | như TC1 | ?expand=submission.tags,submission.assigned_reviewers | prefetch 'submission__tags', 'submission__assigned_reviewers' | Đúng như kết quả mong đợi | Pass |
| U086-BB-07 | event_user: P2 | Sinh tài liệu API (event=None) | gọi get_queryset | Trả về Review.objects.none() | Đúng như kết quả mong đợi | Pass |
| U086-BB-08 | event_user: P3 | Event có review | request anonymous | Trả về Review.objects.none() | Đúng như kết quả mong đợi | Pass |
