# V2-196 · `SubmissionInfoForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 198–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_196_SubmissionInfoForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'lặp'}, {'from': 'B1', 'to': 'B3', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B1', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-196-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 6 → EXIT` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L206 (Sai) |
| P2 | V2-196-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → 5 → EXIT` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L205 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-196-WB-01 | P1 | `test_submission_info_form_save_empty_loop_and_image_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_196_SubmissionInfoForm_save.py` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L206 (Sai) | Pass |
| V2-196-WB-02 | P2 | `test_submission_info_form_save_loop_and_image_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_196_SubmissionInfoForm_save.py` | L199→L200 (lặp); L199→L201 (thoát vòng lặp); L204→L205 (Đúng) | Pass |
