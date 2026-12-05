# V2-147 · `GroupedSelectMultiple.optgroups` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 360–391)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_147_GroupedSelectMultiple_optgroups.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B2', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-147-WB-01 | `START → 1 → 2 → 1 → 6 → 3 → 4 → 3 → 5 → EXIT` | L366→L367 (lặp); L366→L391 (thoát vòng lặp); L370→L371 (Đúng); L370→L376 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-147-WB-01 | P1 | `test_c2_loop_same_group_and_new_group` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_147_GroupedSelectMultiple_optgroups.py` | L366→L367 (lặp); L366→L391 (thoát vòng lặp); L370→L371 (Đúng); L370→L376 (Sai) | Pass |
