# V2-306 · `WriteSessionMailForm.speaker_only_recipients` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 142–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_306_WriteSessionMailForm_speaker_only_recipients.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-306-WB-01 | `START → 1 → 3 → EXIT` | L144→L146 (Sai) |
| P2 | V2-306-WB-02 | `START → 1 → 2 → EXIT` | L144→L145 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-306-WB-01 | P1 | `test_V2_306_C2_branch_L144_false_returns_false_with_filters` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_306_WriteSessionMailForm_speaker_only_recipients.py` | L144→L146 (Sai) | Pass |
| V2-306-WB-02 | P2 | `test_V2_306_C2_branch_L144_true_no_cleaned_data` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_306_WriteSessionMailForm_speaker_only_recipients.py` | L144→L145 (Đúng) | Pass |
