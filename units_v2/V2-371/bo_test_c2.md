# V2-371 · `User.delete_files` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_371_User_delete_files.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'lặp'}, {'from': 'B1', 'to': 'B3', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B1', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-371-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-371-WB-01 | P1 | `test_V2_371_C2_loop_1_iteration` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_371_User_delete_files.py` | L263→L264 (lặp); L263→L265 (thoát vòng lặp) | Pass |
