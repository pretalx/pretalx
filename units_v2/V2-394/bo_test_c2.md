# V2-394 · `Submission.does_accept_feedback` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/submission.py` (dòng 598–602)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_394_Submission_does_accept_feedback.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-394-WB-01 | `START → 1 → 3 → EXIT` | L600→L602 (Sai) |
| P2 | V2-394-WB-02 | `START → 1 → 2 → EXIT` | L600→L601 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-394-WB-01 | P1 | `test_V2_394_C2_L600_false_slot_or_start_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_394_Submission_does_accept_feedback.py` | L600→L602 (Sai) | Pass |
| V2-394-WB-02 | P2 | `test_V2_394_C2_L600_true_slot_and_start_present` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_394_Submission_does_accept_feedback.py` | L600→L601 (Đúng) | Pass |
