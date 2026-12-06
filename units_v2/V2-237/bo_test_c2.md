# V2-237 · `CssField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 214–220)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_237_CssField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-237-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L217→L218 (Đúng); L217→L220 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-237-WB-01 | P1 | `test_css_field_clean_runs_tail_validation_only_when_empty` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_237_CssField_clean.py` | L217→L218 (Đúng); L217→L220 (Sai) | Pass |
