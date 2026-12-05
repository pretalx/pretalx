# V2-298 · `validate_team_has_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/validators/team.py` (dòng 17–19)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_298_validate_team_has_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-298-WB-01 | `START → 1 → 2 → 1 → EXIT` | L18→L19 (Đúng); L18→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-298-WB-01 | P1 | `test_V2_298_C2_branch_L18_true_no_permission` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_298_validate_team_has_permission.py` | L18→L19 (Đúng); L18→thoát hàm (Sai) | Pass |
