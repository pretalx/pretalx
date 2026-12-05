# V2-396 · `Submission.signup_places_left` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 724–728)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_396_Submission_signup_places_left.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-396-BB-05 | Biên | `capacity = 0`, `confirmed_signup_count = 0` (biên dưới sức chứa) | — | `effective_signup_capacity=0`, `confirmed_signup_count=0` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-06 | Cận biên | `capacity = 1`, `confirmed_signup_count = 0` (`min + 1`) | — | `effective_signup_capacity=1`, `confirmed_signup_count=0` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-07 | Biên | `confirmed_signup_count == capacity` (`10`) | `effective_signup_capacity=10` | `confirmed_signup_count=10` | `0` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-08 | Cận biên | `confirmed_signup_count = capacity - 1` (`9`) | `effective_signup_capacity=10` | `confirmed_signup_count=9` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-396-BB-09 | Cận biên | `confirmed_signup_count = capacity + 1` (`11`) | `effective_signup_capacity=10` | `confirmed_signup_count=11` | `0` | Đúng như kết quả mong đợi | Pass |
