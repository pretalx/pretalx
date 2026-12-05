# V2-198 · `Review.display_score` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/models/review.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_198_Review_display_score.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-198-BB-07 | Cận biên | `self.score = -0.01` (biên 0 - 0.01) | `self.score = Decimal("-0.01")` | `Review.display_score.func(self)` | `"-0.01"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-08 | Biên | `self.score = 0.00` (biên 0) | `self.score = Decimal("0.00")` | `Review.display_score.func(self)` | `"0"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-09 | Cận biên | `self.score = 0.01` (biên 0 + 0.01) | `self.score = Decimal("0.01")` | `Review.display_score.func(self)` | `"0.01"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-10 | Cận biên | `self.score = 0.99` (biên 1 - 0.01) | `self.score = Decimal("0.99")` | `Review.display_score.func(self)` | `"0.99"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-11 | Biên | `self.score = 1.00` (biên nguyên 1) | `self.score = Decimal("1.00")` | `Review.display_score.func(self)` | `"1"` | Đúng như kết quả mong đợi | Pass |
| V2-198-BB-12 | Cận biên | `self.score = 1.01` (biên 1 + 0.01) | `self.score = Decimal("1.01")` | `Review.display_score.func(self)` | `"1.01"` | Đúng như kết quả mong đợi | Pass |
