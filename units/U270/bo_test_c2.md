# U270 · `DateTimeField.to_python` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 377–386)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U270_DateTimeField_to_python.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U270-WB-01 | `START → 1 → 2 → 1 → 4 → EXIT` | L379→L380 (Đúng); L379→L386 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U270-WB-01 | P1 | Kịch bản dựng trong test: datetime field to python branches | assert field.to_python(None) is None; assert field.to_python("2025-05-01T12:00:00Z") == valid_dt; assert exc.value.code == "invalid"; … (+1 assert) | L379→L380 (Đúng); L379→L386 (Sai) | Pass |
