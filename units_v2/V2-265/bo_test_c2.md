# V2-265 · `PretalxTable.as_values` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_265_PretalxTable_as_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-265-WB-01 | `START → 1 → 2 → 1 → EXIT` | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-265-WB-01 | P1 | `test_pretalx_table_export_columns_and_as_values` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_265_PretalxTable_as_values.py` | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) | Pass |
