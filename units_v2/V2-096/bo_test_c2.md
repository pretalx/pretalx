# V2-096 · `send_state_mail` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/submission.py` (dòng 383–404)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_096_send_state_mail.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'khớp'}, {'from': 'B1', 'to': 'B3', 'label': 'không khớp'}, {'from': 'B10', 'to': 'B7', 'label': ''}, {'from': 'B2', 'to': 'B6', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'khớp'}, {'from': 'B3', 'to': 'B5', 'label': 'không khớp'}, {'from': 'B4', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'lặp'}, {'from': 'B7', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B8', 'to': 'B10', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B7', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-096-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 6 → EXIT → 7 → 8 → 7 → 9 → EXIT` | L386→L388 (không khớp); L388→L389 (khớp); L394→L397 (lặp); L394→thoát hàm (thoát vòng lặp); L397→L398 (Đúng); L397→L399 (Sai) |
| P2 | V2-096-WB-02 | `START → 1 → 2 → 6 → EXIT` | L386→L387 (khớp); L394→thoát hàm (thoát vòng lặp) |
| P3 | V2-096-WB-03 | `START → 1 → 3 → 5 → EXIT` | L386→L388 (không khớp); L388→L390 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-096-WB-01 | P1 | `test_c2_L386_no_L388_match_rejected_L394_loop_L397_both` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_096_send_state_mail.py` | L386→L388 (không khớp); L388→L389 (khớp); L394→L397 (lặp); L394→thoát hàm (thoát vòng lặp); L397→L398 (Đúng); L397→L399 (Sai) | Pass |
| V2-096-WB-02 | P2 | `test_c2_L386_match_accepted_L394_zero_speakers` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_096_send_state_mail.py` | L386→L387 (khớp); L394→thoát hàm (thoát vòng lặp) | Pass |
| V2-096-WB-03 | P3 | `test_c2_L388_no_default_case_returns` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_096_send_state_mail.py` | L386→L388 (không khớp); L388→L390 (không khớp) | Pass |
