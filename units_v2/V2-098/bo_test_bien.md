# V2-098 · `Submission.signup_status` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 731–741)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_098_Submission_signup_status.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-098-BB-08 | Cận biên | `confirmed_signup_count == capacity - 1` (`9`, `capacity=10`, P1) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=9` | `SignupStatus.OPEN` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-09 | Biên | `confirmed_signup_count == capacity` (`10`, `capacity=10`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=10` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-10 | Cận biên | `confirmed_signup_count == capacity + 1` (`11`, `capacity=10`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=10` | `confirmed_signup_count=11` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-11 | Biên | `capacity == 0`, `confirmed_signup_count == 0` (biên 0, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=0` | `confirmed_signup_count=0` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
| V2-098-BB-12 | Cận biên | `capacity == 0`, `confirmed_signup_count == 1` (`0 + 1`, P2) | `attendee_signup=True`, `requires_signup=True`, `effective_signup_capacity=0` | `confirmed_signup_count=1` | `SignupStatus.FULL` | Đúng như kết quả mong đợi | Pass |
