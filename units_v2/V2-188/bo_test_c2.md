# V2-188 · `UserApiToken.get_endpoint_permissions_display` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/auth_token.py` (dòng 170–181)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_188_UserApiToken_get_endpoint_permissions_display.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-188-WB-01 | `START → 1 → 2 → 1 → 5 → 3 → 1 → 3 → 4 → EXIT` | L172→L173 (lặp); L172→L181 (thoát vòng lặp); L174→L172 (Sai); L174→L175 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-188-WB-01 | P1 | `test_V2_188_C2_02_mixed_empty_and_nonempty_permissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_188_UserApiToken_get_endpoint_permissions_display.py` | L172→L173 (lặp); L172→L181 (thoát vòng lặp); L174→L172 (Sai); L174→L175 (Đúng) | Pass |
