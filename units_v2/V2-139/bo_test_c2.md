# V2-139 · `FormFlowStep.get_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 241–260)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_139_FormFlowStep_get_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-139-WB-01 | `START → 1 → 2 → 1 → 3 → 5 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) |
| P2 | V2-139-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → EXIT` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-139-WB-01 | P1 | `test_c2_loop_one_iteration_valid_no_dropped` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_139_FormFlowStep_get_files.py` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L260 (Sai) | Pass |
| V2-139-WB-02 | P2 | `test_c2_loop_two_iterations_with_file_not_found_and_dropped_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_139_FormFlowStep_get_files.py` | L245→L246 (lặp); L245→L257 (thoát vòng lặp); L257→L258 (Đúng) | Pass |
