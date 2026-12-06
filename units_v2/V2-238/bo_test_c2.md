# V2-238 · `CssField.has_changed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 238–242)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_238_CssField_has_changed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-238-WB-01 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |
| P2 | V2-238-WB-02 | `START → 1 → 2 → EXIT` | L239→L240 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-238-WB-01 | P1 | `test_css_field_has_changed_branches[False-None-data1-True]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_238_CssField_has_changed.py` | L239→L241 (Sai) | Pass |
| V2-238-WB-02 | P2 | `test_css_field_has_changed_branches[True-None-data0-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_238_CssField_has_changed.py` | L239→L240 (Đúng) | Pass |
