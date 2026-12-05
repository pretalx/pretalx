# V2-106 · `get_all_plugins` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/plugins.py` (dòng 23–43)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_106_get_all_plugins.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B2', 'label': ''}, {'from': 'B6', 'to': 'B2', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-106-WB-01 | `START → 1 → 2 → 1 → 7 → 2 → 1 → 2 → 3 → 4 → 5 → 4 → 6 → EXIT` | L32→L33 (lặp); L32→L43 (thoát vòng lặp); L33→L32 (Sai); L33→L34 (Đúng); L39→L40 (Đúng); L39→L42 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-106-WB-01 | P1 | `test_c2_all_branches_meta_and_availability` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_106_get_all_plugins.py` | L32→L33 (lặp); L32→L43 (thoát vòng lặp); L33→L32 (Sai); L33→L34 (Đúng); L39→L40 (Đúng); L39→L42 (Sai) | Pass |
