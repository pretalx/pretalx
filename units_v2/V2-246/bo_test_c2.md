# V2-246 · `settings_keys` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 96–106)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_246_settings_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-246-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L98→L106 (thoát vòng lặp); L98→L99 (lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-246-WB-01 | P1 | `test_settings_keys_extracts_json_and_hierarkey_fields` | Gọi `test_settings_keys_extracts_json_and_hierarkey_fields` | assert log_mod.settings_keys() == []; assert log_mod.settings_keys(FormWithFields, EmptyForm) == ['display_settings.theme', 'display_settings.color… | L98→L106 (thoát vòng lặp); L98→L99 (lặp) | Pass |
