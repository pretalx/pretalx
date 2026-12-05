# V2-285 · `LargeResultSetPage.end_index` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 28–31)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_285_LargeResultSetPage_end_index.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-285-BB-04 | Biên | `len(self.object_list) == 0` (min, P1) | `start_index() = 1` | `object_list = []` | Trả về `0` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-05 | Cận biên | `len(self.object_list) == 1` (min+1, P2), `start_index() == 1` (biên dưới) | `start_index() = 1` | `object_list = ["item1"]` | Trả về `1` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-06 | Cận biên | `len(self.object_list) == 1` (min+1, P2), `start_index() == 2` (min+1) | `start_index() = 2` | `object_list = ["item1"]` | Trả về `2` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-07 | Cận biên | `len(self.object_list) == 2` (min+2, P2), `start_index() == 1` | `start_index() = 1` | `object_list = ["item1", "item2"]` | Trả về `2` | Đúng như kết quả mong đợi | Pass |
