# V2-025 · `TableExportViewData.get` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 162–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_025_TableExportViewData_get.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-025-BB-06 | Biên | `len(filterset.filters) = 0` (min) | `filters={}`, `filterset.filters={}`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/"` (không có query) | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-07 | Cận biên | `len(filterset.filters) = 1` (min+1) | `filters={}`, 1 filter có `initial="x"`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/?f=<EMPTY_VALUE>"` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-08 | Biên | `len(table_export.ordering) = 0` (min) | `filters={}`, `filterset=None`, `ordering=[]` | `get(request)` | Redirect `"/orga/list/"` | Đúng như kết quả mong đợi | Pass |
| V2-025-BB-09 | Cận biên | `len(table_export.ordering) = 1` (min+1) | `filters={}`, `filterset=None`, `ordering=["title"]` | `get(request)` | Redirect `"/orga/list/?sort=title"` | Đúng như kết quả mong đợi | Pass |
