# U030 · `TableExportForm._get_columns` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/exports.py` (dòng 139–161)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U030_TableExportForm__get_columns.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U030-BB-12 | Biên | data['columns']: 0 phần tử | bound, data QueryDict mutable với setlist('columns', []) | columns=[] | fallback table.default_export_columns (đã lọc offered), vd ['title','state'] | Đúng như kết quả mong đợi | Pass |
| U030-BB-13 | Cận biên | data['columns']: 1 phần tử | bound | columns=['title'] | ['title'] | Đúng như kết quả mong đợi | Pass |
