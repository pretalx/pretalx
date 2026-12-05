# V2-197 · `CfP.copy_data_from` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/cfp.py` (dòng 145–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_197_CfP_copy_data_from.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'lặp'}, {'from': 'B3', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B4', 'to': 'B3', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-197-WB-01 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L155→L159 (Sai); L159→L160 (lặp); L159→L161 (thoát vòng lặp) |
| P2 | V2-197-WB-02 | `START → 1 → 2 → 3 → 4 → 3 → 5 → EXIT` | L155→L156 (Đúng); L159→L160 (lặp); L159→L161 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-197-WB-01 | P1 | `test_c2_skip_false_loop_multiple` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_197_CfP_copy_data_from.py` | L155→L159 (Sai); L159→L160 (lặp); L159→L161 (thoát vòng lặp) | Pass |
| V2-197-WB-02 | P2 | `test_c2_skip_true_loop_once` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_197_CfP_copy_data_from.py` | L155→L156 (Đúng); L159→L160 (lặp); L159→L161 (thoát vòng lặp) | Pass |
