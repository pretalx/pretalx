# V2-266 · `PretalxTable.configure_export` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 263–271)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_266_PretalxTable_configure_export.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-266-BB-04 | Biên | `len(columns) = 0`, `len(ordering) = 0` | `default_export_columns=["code"]` | `configure_export([], ordering=[])` | `_set_columns(["code"])`, `_apply_ordering` không được gọi | Đúng như kết quả mong đợi | Pass |
| V2-266-BB-05 | Cận biên | `len(columns) = 1`, `len(ordering) = 1` | `default_export_columns=["code"]`, `_validate_ordering` trả nguyên danh sách | `configure_export(["title"], ordering=["title"])` | `_set_columns(["title"])`, `_apply_ordering` được gọi với `["title"]`, `_order_by == OrderByTuple(["title"])`, `_ordering_applied is True` | Đúng như kết quả mong đợi | Pass |
