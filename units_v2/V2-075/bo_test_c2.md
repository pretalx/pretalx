# V2-075 · `GenerateCode.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 358–377)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_075_GenerateCode_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B5', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-075-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 8 → EXIT` | L359→L363 (Sai); L363→L367 (Sai); L375→L376 (Đúng); L375→L377 (Sai) |
| P2 | V2-075-WB-02 | `START → 1 → 2 → EXIT` | L359→L360 (Đúng) |
| P3 | V2-075-WB-03 | `START → 1 → 3 → 4 → EXIT` | L359→L363 (Sai); L363→L364 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-075-WB-01 | P1 | `test_V2_075_C2_branch_retry_exhausted_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_075_GenerateCode_save.py` | L359→L363 (Sai); L363→L367 (Sai); L375→L376 (Đúng); L375→L377 (Sai) | Pass |
| V2-075-WB-02 | P2 | `test_V2_075_C2_branch_has_code_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_075_GenerateCode_save.py` | L359→L360 (Đúng) | Pass |
| V2-075-WB-03 | P3 | `test_V2_075_C2_branch_no_code_with_update_fields_succeeds` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_075_GenerateCode_save.py` | L359→L363 (Sai); L363→L364 (Đúng) | Pass |
