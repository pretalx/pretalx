# V2-149 · `log_settings_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 178–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_149_log_settings_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-149-WB-01 | `START → 1 → 2 → 4 → 5 → EXIT` | L183→L184 (Đúng); L189→L190 (Đúng) |
| P2 | V2-149-WB-02 | `START → 1 → 3 → 4 → EXIT` | L183→L186 (Sai); L189→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-149-WB-01 | P1 | `test_c2_css_changed_and_force_triggers_second_log` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_149_log_settings_changes.py` | L183→L184 (Đúng); L189→L190 (Đúng) | Pass |
| V2-149-WB-02 | P2 | `test_c2_css_unchanged_and_no_second_log` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_149_log_settings_changes.py` | L183→L186 (Sai); L189→thoát hàm (Sai) | Pass |
