# V2-040 · `User.get_events_with_any_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 289–311)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_040_User_get_events_with_any_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B9', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B12', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B11', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B9', 'label': 'Sai'}, {'from': 'B7', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B8', 'label': 'lặp'}, {'from': 'B8', 'to': 'B7', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'lặp'}, {'from': 'B9', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-040-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 5 → 11 → 6 → 7 → 6 → 9 → 7 → 5 → 7 → 8 → 9 → 5 → 9 → 10 → EXIT` | L290→L293 (Sai); L293→L294 (Đúng); L295→L296 (lặp); L295→L302 (thoát vòng lặp); L296→L297 (Đúng); L296→L300 (Sai); L297→L295 (thoát vòng lặp); L297→L298 (lặp); L300→L295 (thoát vòng lặp); L300→L301 (lặp) |
| P2 | V2-040-WB-02 | `START → 1 → 3 → 12 → EXIT` | L290→L293 (Sai); L293→L304 (Sai) |
| P3 | V2-040-WB-03 | `START → 1 → 2 → EXIT` | L290→L291 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-040-WB-01 | P1 | `test_c2_L295_loop_L296_true_and_false_inner_loops_0_and_1` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_040_User_get_events_with_any_permission.py` | L290→L293 (Sai); L293→L294 (Đúng); L295→L296 (lặp); L295→L302 (thoát vòng lặp); L296→L297 (Đúng); L296→L300 (Sai); L297→L295 (thoát vòng lặp); L297→L298 (lặp); L300→L295 (thoát vòng lặp); L300→L301 (lặp) | Pass |
| V2-040-WB-02 | P2 | `test_c2_L290_false_L293_false_db_query` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_040_User_get_events_with_any_permission.py` | L290→L293 (Sai); L293→L304 (Sai) | Pass |
| V2-040-WB-03 | P3 | `test_c2_L290_true_admin` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_040_User_get_events_with_any_permission.py` | L290→L291 (Đúng) | Pass |
