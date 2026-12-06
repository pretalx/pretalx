# V2-256 · `ColourColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 145–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_256_ColourColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-256-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L146→L147 (Đúng); L146→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-256-WB-01 | P1 | `test_colour_column_value_with_and_without_color_attr` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_256_ColourColumn_value.py` | L146→L147 (Đúng); L146→L148 (Sai) | Pass |
