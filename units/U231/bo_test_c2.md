# U231 · `settings_keys` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 96–106)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U231_settings_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U231-WB-01 | `START → 2 → 4 → 2 → 3 → EXIT` | L98→L106 (thoát vòng lặp); L98→L99 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U231-WB-01 | P1 | Kịch bản dựng trong test: extracts json and hierarkey fields | assert log_mod.settings_keys() == []; assert log_mod.settings_keys(FormWithFields, EmptyForm) == [ "display_settings.theme", "display_settings.color", "settings.mail_from", "settings.reply_to", ] | L98→L106 (thoát vòng lặp); L98→L99 (lặp) | Pass |
