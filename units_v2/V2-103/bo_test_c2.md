# V2-103 · `InfoStep.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 201–216)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_103_InfoStep_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B5', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'lặp'}, {'from': 'B3', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B4', 'to': 'B3', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-103-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 5 → 6 → 8 → EXIT` | L204→L205 (Đúng); L206→L207 (lặp); L206→L212 (thoát vòng lặp); L214→L216 (Sai) |
| P2 | V2-103-WB-02 | `START → 1 → 2 → 3 → 5 → 6 → 7 → EXIT` | L204→L205 (Đúng); L206→L212 (thoát vòng lặp); L214→L215 (Đúng) |
| P3 | V2-103-WB-03 | `START → 1 → 5 → 6 → 8 → EXIT` | L204→L212 (Sai); L214→L216 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-103-WB-01 | P1 | `test_c2_formset_multiple_forms_with_and_without_stored_files` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_103_InfoStep_get_context_data.py` | L204→L205 (Đúng); L206→L207 (lặp); L206→L212 (thoát vòng lặp); L214→L216 (Sai) | Pass |
| V2-103-WB-02 | P2 | `test_c2_formset_empty_forms_and_resources_enabled` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_103_InfoStep_get_context_data.py` | L204→L205 (Đúng); L206→L212 (thoát vòng lặp); L214→L215 (Đúng) | Pass |
| V2-103-WB-03 | P3 | `test_c2_formset_none_and_resources_disabled` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_103_InfoStep_get_context_data.py` | L204→L212 (Sai); L214→L216 (Sai) | Pass |
