# V2-178 · `EventDashboardView.get_plugin_tiles` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 299–306)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_178_EventDashboardView_get_plugin_tiles.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'B2', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-178-WB-01 | `START → 1 → 2 → 1 → 5 → 2 → 3 → 2 → 4 → EXIT` | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng); L302→L305 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-178-WB-01 | P1 | `test_V2_178_C2_04_two_responses_both_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_178_EventDashboardView_get_plugin_tiles.py` | L301→L302 (lặp); L301→L306 (thoát vòng lặp); L302→L303 (Đúng); L302→L305 (Sai) | Pass |
