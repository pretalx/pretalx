# U325 · `CssField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 214–220)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U325_CssField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U325-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L217→L218 (Đúng); L217→L220 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U325-WB-01 | P1 | Kịch bản dựng trong test: css field clean runs tail validation only when empty | assert result_empty is None; assert validate_calls == [None]; assert run_calls == [None]; … (+3 assert) | L217→L218 (Đúng); L217→L220 (Sai) | Pass |
