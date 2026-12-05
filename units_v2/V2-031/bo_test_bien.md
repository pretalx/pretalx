# V2-031 · `JSONSerializer.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 169–182)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_031_JSONSerializer_format_value.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-031-BB-09 | Biên | `len(list) = 0` (`[]`) | `self.locale = None` | `[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-10 | Cận biên | `len(list) = 1` (`[Decimal("0.01")]`) | `self.locale = None` | `[Decimal("0.01")]` | `["0.01"]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-11 | Biên | `len(set) = 0` (`set()`) | `self.locale = None` | `set()` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-031-BB-12 | Cận biên | `len(set) = 1` (`{1}`) | `self.locale = None` | `{1}` | `[1]` | Đúng như kết quả mong đợi | Pass |
