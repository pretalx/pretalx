# V2-074 · `settings_snapshot` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 152–174)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_074_settings_snapshot.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-074-WB-01 | `START → 1 → 2 → 1 → 9 → 3 → 4 → 3 → 8 → 5 → 6 → 5 → 7 → 9 → 10 → 9 → 11 → EXIT` | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-074-WB-01 | P1 | `test_settings_snapshot_handles_json_defaults_and_hierarkey` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_074_settings_snapshot.py` | L155→L156 (lặp); L155→L168 (thoát vòng lặp); L157→L158 (Đúng); L157→L165 (Sai); L160→L161 (Đúng); L160→L163 (Sai); L168→L169 (lặp); L168→L174 (thoát vòng lặp) | Pass |
