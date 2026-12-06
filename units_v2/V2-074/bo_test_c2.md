# V2-074 · `settings_snapshot` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 152–174)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_074_settings_snapshot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-074-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 8 → 9 → 8 → 10 → EXIT ; START → 1 → 2 → 3 → 7 → 2 → 8 → 9 → 8 → 10 → EXIT ; START → 1 → 2 → 3 → 4 → 6 → 2 → 8 → 9 → 8 → 10 → EXIT` | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-074-WB-01 | P1 | `test_settings_snapshot_handles_json_defaults_and_hierarkey` | obj = SimpleNamespace(locales=['en'], settings=SimpleNamespace(custom_flag='yes'), get_in…; snapshot = log_mod.settings_snapshot(obj, SettingsForm) | assert snapshot['display_settings.existing'] == 'dark'; assert snapshot['display_settings.missing'] == 'default-val'; assert snapshot['empty_json.from_none'] == 'none-default' (+3 assert) | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) | Pass |
