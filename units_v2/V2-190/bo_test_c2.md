# V2-190 · `validate_email_unique` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/validators.py` (dòng 8–27)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_190_validate_email_unique.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-190-WB-01 | `START → 1 → 2 → 3 → EXIT` | L18→L19 (Đúng); L20→thoát hàm (Sai) |
| P2 | V2-190-WB-02 | `START → 1 → 3 → 4 → EXIT` | L18→L20 (Sai); L20→L21 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-190-WB-01 | P1 | `test_V2_190_C2_01_exclude_user_present_and_no_collision` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_190_validate_email_unique.py` | L18→L19 (Đúng); L20→thoát hàm (Sai) | Pass |
| V2-190-WB-02 | P2 | `test_V2_190_C2_02_exclude_user_none_and_collision_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_190_validate_email_unique.py` | L18→L20 (Sai); L20→L21 (Đúng) | Pass |
