# V2-048 · `find_slots` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_048_find_slots.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'lặp'}, {'from': 'B1', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'B1', 'label': ''}, {'from': 'B4', 'to': 'B1', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B1', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B6', 'to': 'B5', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B5', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-048-WB-01 | `START → 1 → 2 → 1 → EXIT → 2 → 3 → 2 → 4 → 1 → 4 → 5 → 1 → 5 → 6 → 7 → 5 → 7 → 8 → EXIT` | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-048-WB-01 | P1 | `test_c2_all_node_branches_and_loops` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_048_find_slots.py` | L81→L82 (lặp); L81→thoát hàm (thoát vòng lặp); L82→L83 (Đúng); L82→L84 (Sai); L84→L81 (Sai); L84→L85 (Đúng); L85→L81 (thoát vòng lặp); L85→L86 (lặp); L87→L85 (Sai); L87→L88 (Đúng) | Pass |
