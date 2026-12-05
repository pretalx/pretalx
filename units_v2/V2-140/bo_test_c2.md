# V2-140 · `InfoStep.is_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 163–185)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_140_InfoStep_is_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B5', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-140-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L165→L167 (Sai); L178→L185 (Sai) |
| P2 | V2-140-WB-02 | `START → 1 → 2 → EXIT` | L165→L166 (Đúng) |
| P3 | V2-140-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L165→L167 (Sai); L178→L183 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-140-WB-01 | P1 | `test_c2_branch_file_validation_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_140_InfoStep_is_valid.py` | L165→L167 (Sai); L178→L185 (Sai) | Pass |
| V2-140-WB-02 | P2 | `test_c2_branch_resources_disabled` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_140_InfoStep_is_valid.py` | L165→L166 (Đúng) | Pass |
| V2-140-WB-03 | P3 | `test_c2_branch_resources_enabled_required_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_140_InfoStep_is_valid.py` | L165→L167 (Sai); L178→L183 (Đúng) | Pass |
