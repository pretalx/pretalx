# U376 · `ReviewDashboard.can_accept_submissions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/review.py` (dòng 102–107)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U376_ReviewDashboard_can_accept_submissions.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U376-BB-04 | Biên | số SUBMITTED: 0 (min-1) | event E, user U, ReviewDashboard với request.event=E, request.user=U; U có quyền accept/reject | E không có submission SUBMITTED | False | Đúng như kết quả mong đợi | Pass |
| U376-BB-05 | Biên | số SUBMITTED: 1 (min) | event E, user U, ReviewDashboard với request.event=E, request.user=U; U có quyền | E có 1 submission SUBMITTED | True | Đúng như kết quả mong đợi | Pass |
| U376-BB-06 | Cận biên | số SUBMITTED: 2 (min+1) | event E, user U, ReviewDashboard với request.event=E, request.user=U; U có quyền | E có 2 submission SUBMITTED | True | Đúng như kết quả mong đợi | Pass |
