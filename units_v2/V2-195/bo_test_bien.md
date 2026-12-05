# V2-195 · `ReviewCountFilter.filter` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 343–349)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_195_ReviewCountFilter_filter.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-195-BB-07 | Biên | `low = 0` (biên falsy của `low`) | `self.max_count = 10`, stub `qs` | `filter(qs, (0, None))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-08 | Cận biên | `low = 1` (`0 + 1`, cận biên truthy của `low`) | `self.max_count = 10`, stub `qs` | `filter(qs, (1, None))` | Gọi `qs.filter(review_count__gte=1)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-09 | Biên | `high = 0` (biên dưới hợp lệ, `0 < max_count`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 0))` | Gọi `qs.filter(review_count__lte=0)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-10 | Cận biên | `high = 9` (`max_count - 1`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 9))` | Gọi `qs.filter(review_count__lte=9)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-11 | Biên | `high = 10` (`max_count`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 10))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-12 | Cận biên | `high = 11` (`max_count + 1`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 11))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
