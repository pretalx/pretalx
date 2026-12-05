# V2-394 · `Submission.does_accept_feedback` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 598–602)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_394_Submission_does_accept_feedback.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-394-BB-05 | Biên | `slot.start == now()` (`2026-06-01 12:00:00`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 12:00:00` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-06 | Cận biên | `slot.start = now() - 1 giây` (`2026-06-01 11:59:59`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 11:59:59` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-394-BB-07 | Cận biên | `slot.start = now() + 1 giây` (`2026-06-01 12:00:01`) | `now() = 2026-06-01 12:00:00` | `slot.start=2026-06-01 12:00:01` | `False` | Đúng như kết quả mong đợi | Pass |
