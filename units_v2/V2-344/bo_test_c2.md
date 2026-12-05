# V2-344 · `TeamView.perform_delete` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 172–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_344_TeamView_perform_delete.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B4', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-344-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L183→L184 (lặp); L183→L185 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-344-WB-01 | P1 | `test_c2_loop_L183_one_and_two_iterations` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_344_TeamView_perform_delete.py` | L183→L184 (lặp); L183→L185 (thoát vòng lặp) | Pass |
