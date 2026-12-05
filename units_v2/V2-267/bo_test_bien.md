# V2-267 · `resolve_choices` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 27–30)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_267_resolve_choices.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-267-BB-06 | Biên | `len(value) = 0` (`list` rỗng) | `choices={"a": "A"}` | `resolve_choices(choices, [])` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-07 | Cận biên | `len(value) = 1` (1 phần tử, không có dấu phẩy) | `choices={"a": "A"}` | `resolve_choices(choices, ["a"])` | `"A"` | Đúng như kết quả mong đợi | Pass |
| V2-267-BB-08 | Cận biên | `len(value) = 2` (2 phần tử, có dấu `", "`) | `choices={"a": "A", "b": "B"}` | `resolve_choices(choices, ["a", "b"])` | `"A, B"` | Đúng như kết quả mong đợi | Pass |
