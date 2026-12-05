# U269 · `CssField.has_changed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 238–242)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U269_CssField_has_changed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U269-WB-01 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |
| P2 | U269-WB-02 | `START → 1 → 2 → EXIT` | L239→L240 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U269-WB-01 | P1 | disabled=False; initial=None; data=[<SimpleUploadedFile: a.css (text/plain)>, ''] | expected=True ¦ assert field.has_changed(initial, data) is expected | L239→L241 (Sai) | Pass |
| U269-WB-02 | P2 | disabled=True; initial=None; data=[None, 'changed {}'] | expected=False ¦ assert field.has_changed(initial, data) is expected | L239→L240 (Đúng) | Pass |
