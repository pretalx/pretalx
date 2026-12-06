# V2-238 · `CssField.has_changed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 238–242)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_238_CssField_has_changed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-238-WB-01 | `START → 1 → 2 → EXIT` | L239→L240 (Đúng) |
| P2 | V2-238-WB-02 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |
| P3 | V2-238-WB-03 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |
| P4 | V2-238-WB-04 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-238-WB-01 | P1 | `test_css_field_has_changed_branches[True-None-data0-False]` | Tham số (disabled, initial, data, expected) = (True, None, [None, 'changed {}'], False); field = CssField(required=False, disabled=disabled) | assert field.has_changed(initial, data) is expected | L239→L240 (Đúng) | Pass |
| V2-238-WB-02 | P2 | `test_css_field_has_changed_branches[False-None-data1-True]` | Tham số (disabled, initial, data, expected) = (False, None, [SimpleUploadedFile('a.css', b'x'), ''], True); field = CssField(required=False, disabled=disabled) | assert field.has_changed(initial, data) is expected | L239→L241 (Sai) | Pass |
| V2-238-WB-03 | P3 | `test_css_field_has_changed_branches[False-None-data2-True]` | Tham số (disabled, initial, data, expected) = (False, None, [None, 'other {}'], True); field = CssField(required=False, disabled=disabled) | assert field.has_changed(initial, data) is expected | L239→L241 (Sai) | Pass |
| V2-238-WB-04 | P4 | `test_css_field_has_changed_branches[False-None-data3-False]` | Tham số (disabled, initial, data, expected) = (False, None, [None, ''], False); field = CssField(required=False, disabled=disabled) | assert field.has_changed(initial, data) is expected | L239→L241 (Sai) | Pass |
