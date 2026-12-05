# U376 · `ReviewDashboard.can_accept_submissions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 102–107)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U376_ReviewDashboard_can_accept_submissions.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số submission state=SUBMITTED trong event | K1: >=1 | K0: 0 (chỉ có submission ở trạng thái khác hoặc không có) | 0, 1, 2 (min=1 để True) |
| user.has_perm('submission.accept_or_reject_submission', event) | Q1: True; Q2: False | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U376-BB-01 | số SUBMITTED: K1; has_perm: Q1 | event E, user U, ReviewDashboard với request.event=E, request.user=U; U có quyền accept/reject | E có 1 submission SUBMITTED và 1 ACCEPTED | True | Đúng như kết quả mong đợi | Pass |
| U376-BB-02 | số SUBMITTED: K1; has_perm: Q2 | event E, user U, ReviewDashboard với request.event=E, request.user=U; U chỉ là reviewer, không có quyền accept/reject | E có 1 submission SUBMITTED | False | Đúng như kết quả mong đợi | Pass |
| U376-BB-03 | số SUBMITTED: K0; has_perm: Q1 | event E, user U, ReviewDashboard với request.event=E, request.user=U; U có quyền | E có 1 ACCEPTED, 1 REJECTED, 0 SUBMITTED | False | Đúng như kết quả mong đợi | Pass |
