# V2-240 · `ProfilePictureField.has_changed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 352–355)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_240_ProfilePictureField_has_changed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-240-WB-01 | `START → 1 → 3 → EXIT` | L353→L355 (Sai) |
| P2 | V2-240-WB-02 | `START → 1 → 2 → EXIT` | L353→L354 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-240-WB-01 | P1 | `test_V2_240_C2_branch_L353_false_dict_keep_and_change` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_240_ProfilePictureField_has_changed.py` | L353→L355 (Sai) | Pass |
| V2-240-WB-02 | P2 | `test_V2_240_C2_branch_L353_true_not_dict` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_240_ProfilePictureField_has_changed.py` | L353→L354 (Đúng) | Pass |
