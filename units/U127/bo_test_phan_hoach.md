# U127 · `SubmissionViewSet.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/submission.py` (dòng 258–295)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U127_SubmissionViewSet_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.event | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| expand speakers (expands_path('speakers')) | P1: không; P2: 'speakers' hoặc 'speakers.*' |  | không có biên số – chỉ phân hoạch |
| can_change_submissions | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| event.cfp.request_availabilities | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| answer_prefetches (expand answers/speakers.answers) | P1: rỗng; P2: khác rỗng |  | không có biên số – chỉ phân hoạch |
| feature flag attendee_signup | P1: bật; P2: tắt |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U127-BB-01 | event: P1; expand: P1; can_change: P1; cfp: P1; answer_prefetches: P1; flag: P2 | Submission code 'BBB','AAA'; user orga; request_availabilities=True; attendee_signup tắt | GET /submissions/ | Kết quả theo code: AAA, BBB; prefetch có reviews, assigned_reviewers, invitations; không có speakers__answers; không annotate signup | Đúng như kết quả mong đợi | Pass |
| U127-BB-02 | expand: P2; can_change: P1; cfp: P1; answer_prefetches: P1; flag: P1 | request_availabilities=True; orga; attendee_signup bật, current_schedule có slot | GET /submissions/?expand=speakers | prefetch có 'speakers__answers' và 'speakers__availabilities' và reviews...; queryset được annotate signup status | Đúng như kết quả mong đợi | Pass |
| U127-BB-03 | expand: P2; can_change: P2; cfp: P2; answer_prefetches: P2; flag: P2 | Anonymous, lịch public; request_availabilities=False; attendee_signup tắt | GET /submissions/?expand=speakers,answers.question | Chỉ submission public (submissions_for_user); có speakers__answers, KHÔNG có speakers__availabilities, không prefetch reviews; có thêm prefetch từ answer_prefetches('answers') | Đúng như kết quả mong đợi | Pass |
| U127-BB-04 | event: P2 | Sinh tài liệu API | event=None | Trả về self.queryset | Đúng như kết quả mong đợi | Pass |
