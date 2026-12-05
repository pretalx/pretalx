# V2-389 · `ReviewPhase.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/review.py` (dòng 266–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_389_ReviewPhase_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-389-BB-06 | Biên | `end == start` (`2026-06-01 12:00:00`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 12:00:00` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-07 | Cận biên | `end = start - 1 giây` (`2026-06-01 11:59:59`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 11:59:59` | `ValidationError` tại trường `"end"` | Đúng như kết quả mong đợi | Pass |
| V2-389-BB-08 | Cận biên | `end = start + 1 giây` (`2026-06-01 12:00:01`) | `super().clean` được stub | `start=2026-06-01 12:00:00`, `end=2026-06-01 12:00:01` | Không lỗi, trả về `None` | Đúng như kết quả mong đợi | Pass |
