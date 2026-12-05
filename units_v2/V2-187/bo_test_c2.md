# V2-187 · `UserApiToken.has_endpoint_permission` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 110–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_187_UserApiToken_has_endpoint_permission.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B5', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-187-WB-01 | `START → 1 → 3 → 4 → EXIT` | L111→L114 (Sai); L114→L115 (Đúng) |
| P2 | V2-187-WB-02 | `START → 1 → 2 → EXIT` | L111→L113 (Đúng) |
| P3 | V2-187-WB-03 | `START → 1 → 3 → 5 → EXIT` | L111→L114 (Sai); L114→L116 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-187-WB-01 | P1 | `test_V2_187_C2_02_unknown_method_maps_to_actions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_187_UserApiToken_has_endpoint_permission.py` | L111→L114 (Sai); L114→L115 (Đúng) | Pass |
| V2-187-WB-02 | P2 | `test_V2_187_C2_01_partial_update_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_187_UserApiToken_has_endpoint_permission.py` | L111→L113 (Đúng) | Pass |
| V2-187-WB-03 | P3 | `test_V2_187_C2_03_known_permission_choice` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_187_UserApiToken_has_endpoint_permission.py` | L111→L114 (Sai); L114→L116 (Sai) | Pass |
