# U233 · `PretalxTable.export_columns` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 241–247)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U233_PretalxTable_export_columns.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U233-WB-01 | `START → 1 → EXIT` | for column in self.columns = lặp; for column in self.columns = thoát; column.column.exclude_from_export = Sai; column.column.exclude_from_export = Đúng; column.name not in ("pk", "actions", "code") = Sai; column.name not in ("pk", "actions", "code") = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U233-WB-01 | P1 | Kịch bản dựng trong test: pretalx table export columns and as values | assert export_names == ["title", "state", "static_col"]; assert len(rows) == 3; assert rows[0][0] == "ID"; … (+4 assert) | for column in self.columns = lặp; for column in self.columns = thoát; column.column.exclude_from_export = Sai; column.column.exclude_from_export = Đúng; column.name not in ("pk", "actions", "code") = Sai; column.name not in ("pk", "actions", "code") = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`6/6`).
