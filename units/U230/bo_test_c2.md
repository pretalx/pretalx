# U230 · `TablePreferencesForm._is_configurable` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/tables.py` (dòng 92–99)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U230_TablePreferencesForm__is_configurable.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U230-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L93→L94 (Đúng); L93→L95 (Sai); L96→L97 (Đúng); L96→L99 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U230-WB-01 | P1 | Kịch bản dựng trong test: table preferences form is configurable branches | assert regular_form._is_configurable("actions", columns["actions"]) is False; assert regular_form._is_configurable("export_only", columns["export_only"]) is False; assert regular_form._is_configurable("code", columns["code"]) is True; … (+7 assert) | L93→L94 (Đúng); L93→L95 (Sai); L96→L97 (Đúng); L96→L99 (Sai) | Pass |
