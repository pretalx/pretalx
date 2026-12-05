# U373 · `TableExportView.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U373_TableExportView_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U373-WB-01 | `START → 1 → EXIT` | for table_class in usable_export_tables(event, se… = lặp; for table_class in usable_export_tables(event, se… = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U373-WB-01 | P1 | Kịch bản dựng trong test: table export view get queryset filters by usable table names | assert result == "filtered-qs"; assert filter_calls == [{"table__in": {"TableA", "TableB"}}] | for table_class in usable_export_tables(event, se… = lặp; for table_class in usable_export_tables(event, se… = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
