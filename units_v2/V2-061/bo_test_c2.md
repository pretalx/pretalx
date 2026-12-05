# V2-061 · `PermissionRequired.permission_action` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 175–189)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_061_PermissionRequired_permission_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B9', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B6', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-061-WB-01 | `START → 1 → 2 → 3 → 5 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) |
| P2 | V2-061-WB-02 | `START → 1 → 9 → 11 → EXIT` | L177→L187 (Sai); L187→L189 (Sai) |
| P3 | V2-061-WB-03 | `START → 1 → 2 → 6 → 7 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) |
| P4 | V2-061-WB-04 | `START → 1 → 2 → 3 → 4 → EXIT` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) |
| P5 | V2-061-WB-05 | `START → 1 → 2 → 6 → 8 → EXIT` | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) |
| P6 | V2-061-WB-06 | `START → 1 → 9 → 10 → EXIT` | L177→L187 (Sai); L187→L188 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-061-WB-01 | P1 | `test_c2_kwargs_no_id_create_perm_allowed_returns_create` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L182 (Sai) | Pass |
| V2-061-WB-02 | P2 | `test_c2_kwargs_empty_write_denied` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L187 (Sai); L187→L189 (Sai) | Pass |
| V2-061-WB-03 | P3 | `test_c2_kwargs_no_id_no_create_perm_write_allowed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L178 (Đúng); L178→L183 (Sai); L183→L185 (Đúng) | Pass |
| V2-061-WB-04 | P4 | `test_c2_kwargs_no_id_create_perm_denied_raises_404` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L178 (Đúng); L178→L180 (Đúng); L180→L181 (Đúng) | Pass |
| V2-061-WB-05 | P5 | `test_c2_kwargs_no_id_no_create_perm_write_denied` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L178 (Đúng); L178→L183 (Sai); L183→L186 (Sai) | Pass |
| V2-061-WB-06 | P6 | `test_c2_kwargs_with_pk_write_allowed` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_061_PermissionRequired_permission_action.py` | L177→L187 (Sai); L187→L188 (Đúng) | Pass |
