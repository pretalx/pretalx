# V2-046 · `InfoStep.get_resource_formset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 106–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_046_InfoStep_get_resource_formset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B11', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B9', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'lặp'}, {'from': 'B5', 'to': 'B8', 'label': 'thoát vòng lặp'}, {'from': 'B6', 'to': 'B5', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B5', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-046-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 6 → 9 → 7 → 6 → 7 → 8 → EXIT` | L107→L109 (Sai); L113→L115 (Đúng); L116→L117 (lặp); L116→L119 (thoát vòng lặp); L117→L116 (Sai); L117→L118 (Đúng) |
| P2 | V2-046-WB-02 | `START → 1 → 3 → 4 → 10 → 11 → 12 → EXIT` | L107→L109 (Sai); L113→L125 (Sai); L126→L127 (Đúng) |
| P3 | V2-046-WB-03 | `START → 1 → 2 → EXIT` | L107→L108 (Đúng) |
| P4 | V2-046-WB-04 | `START → 1 → 3 → 4 → 10 → 11 → 13 → EXIT` | L107→L109 (Sai); L113→L125 (Sai); L126→L132 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-046-WB-01 | P1 | `test_c2_post_loop_both_key_present_and_absent` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_046_InfoStep_get_resource_formset.py` | L107→L109 (Sai); L113→L115 (Đúng); L116→L117 (lặp); L116→L119 (thoát vòng lặp); L117→L116 (Sai); L117→L118 (Đúng) | Pass |
| V2-046-WB-02 | P2 | `test_c2_non_post_with_stored_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_046_InfoStep_get_resource_formset.py` | L107→L109 (Sai); L113→L125 (Sai); L126→L127 (Đúng) | Pass |
| V2-046-WB-03 | P3 | `test_c2_disabled_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_046_InfoStep_get_resource_formset.py` | L107→L108 (Đúng) | Pass |
| V2-046-WB-04 | P4 | `test_c2_non_post_without_stored_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_046_InfoStep_get_resource_formset.py` | L107→L109 (Sai); L113→L125 (Sai); L126→L132 (Sai) | Pass |
