# U116 · `settings_snapshot` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 152–174)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U116_settings_snapshot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U116-WB-01 | `START → 2 → 3 → 2 → 8 → 3 → 4 → 3 → 7 → 4 → 5 → 4 → 6 → 8 → 9 → 8 → 10 → EXIT` | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U116-WB-01 | P1 | Kịch bản dựng trong test: handles json defaults and hierarkey | assert snapshot["display_settings.existing"] == "dark"; assert snapshot["display_settings.missing"] == "default-val"; assert snapshot["empty_json.from_none"] == "none-default"; … (+3 assert) | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) | Pass |
