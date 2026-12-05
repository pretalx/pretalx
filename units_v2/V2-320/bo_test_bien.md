# V2-320 · `TableExportTable.count_filters` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/tables/table_export.py` (dòng 76–84)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_320_TableExportTable_count_filters.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-320-BB-05 | Biên | `len(record.filters) = 0` (`{}`) | `record.filters = {}` | `TableExportTable.count_filters(self_gia, record)` | `0`, không gọi `get_filter_defaults` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-06 | Cận biên | `len(record.filters) = 1` (min+1, 1 filter khác mặc định) | `defaults = {}`; `record.filters = {"state": "accepted"}` | `TableExportTable.count_filters(self_gia, record)` | `1` | Đúng như kết quả mong đợi | Pass |
| V2-320-BB-07 | Cận biên | `len(record.filters) = 2` (2 filter khác mặc định) | `defaults = {}`; `record.filters = {"state": "accepted", "track": "2"}` | `TableExportTable.count_filters(self_gia, record)` | `2` | Đúng như kết quả mong đợi | Pass |
