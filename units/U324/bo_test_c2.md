# U324 · `ImageField.validate` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 181–185)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U324_ImageField_validate.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U324-WB-01 | `START → 1 → 2 → 1 → EXIT` | L184→L185 (Đúng); L184→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U324-WB-01 | P1 | Kịch bản dựng trong test: image field validate calls validate image only for uploaded file | assert calls == []; assert calls == [uploaded] | L184→L185 (Đúng); L184→thoát hàm (Sai) | Pass |
