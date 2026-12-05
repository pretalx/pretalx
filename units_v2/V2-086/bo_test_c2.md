# V2-086 · `MailDetail.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 350–378)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_086_MailDetail_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B9', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B9', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B9', 'label': ''}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-086-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L371 (Đúng) |
| P2 | V2-086-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L352→L353 (Đúng); L354→L355 (Đúng) |
| P3 | V2-086-WB-03 | `START → 1 → 3 → 5 → 9 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L378 (Sai) |
| P4 | V2-086-WB-04 | `START → 1 → 3 → 5 → 6 → 8 → EXIT` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L376 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-086-WB-01 | P1 | `test_V2_086_C2_non_edit_sent_with_template` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_086_MailDetail_get_context_data.py` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L371 (Đúng) | Pass |
| V2-086-WB-02 | P2 | `test_V2_086_C2_history_true_edit_no_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_086_MailDetail_get_context_data.py` | L352→L353 (Đúng); L354→L355 (Đúng) | Pass |
| V2-086-WB-03 | P3 | `test_V2_086_C2_non_edit_draft` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_086_MailDetail_get_context_data.py` | L352→L354 (Sai); L354→L369 (Sai); L369→L378 (Sai) | Pass |
| V2-086-WB-04 | P4 | `test_V2_086_C2_non_edit_sent_without_template` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_086_MailDetail_get_context_data.py` | L352→L354 (Sai); L354→L369 (Sai); L369→L370 (Đúng); L370→L376 (Sai) | Pass |
