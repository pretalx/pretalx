# V2-062 · `apply_plugin_changes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/plugins.py` (dòng 7–23)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_062_apply_plugin_changes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'lặp'}, {'from': 'B3', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B4', 'to': 'B3', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B3', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'lặp'}, {'from': 'B6', 'to': 'B9', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B6', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B8', 'to': 'B6', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-062-WB-01 | `START → 1 → 3 → 4 → 3 → 6 → 4 → 3 → 4 → 5 → 6 → 9 → EXIT` | L12→L15 (Sai); L15→L16 (lặp); L15→L18 (thoát vòng lặp); L16→L15 (Sai); L16→L17 (Đúng); L18→L22 (thoát vòng lặp) |
| P2 | V2-062-WB-02 | `START → 1 → 3 → 6 → 7 → 6 → 9 → 7 → 6 → 7 → 8 → EXIT` | L12→L15 (Sai); L15→L18 (thoát vòng lặp); L18→L19 (lặp); L18→L22 (thoát vòng lặp); L19→L18 (Sai); L19→L20 (Đúng) |
| P3 | V2-062-WB-03 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-062-WB-01 | P1 | `test_c2_install_two_plugins_with_and_without_hook_zero_uninstall` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_062_apply_plugin_changes.py` | L12→L15 (Sai); L15→L16 (lặp); L15→L18 (thoát vòng lặp); L16→L15 (Sai); L16→L17 (Đúng); L18→L22 (thoát vòng lặp) | Pass |
| V2-062-WB-02 | P2 | `test_c2_uninstall_with_hook_without_hook_and_missing_zero_install` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_062_apply_plugin_changes.py` | L12→L15 (Sai); L15→L18 (thoát vòng lặp); L18→L19 (lặp); L18→L22 (thoát vòng lặp); L19→L18 (Sai); L19→L20 (Đúng) | Pass |
| V2-062-WB-03 | P3 | `test_c2_target_equals_active_returns_early` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_062_apply_plugin_changes.py` | L12→L13 (Đúng) | Pass |
