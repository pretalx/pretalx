# V2-170 · `send_outbox_mails` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_170_send_outbox_mails.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B5', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B2', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B2', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-170-WB-01 | `START → 1 → 2 → 1 → 5 → 3 → 4 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) |
| P2 | V2-170-WB-02 | `START → 1 → 2 → 1 → 5 → 3 → 1 → EXIT` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-170-WB-01 | P1 | `test_c2_loop_with_progress_and_exception` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_170_send_outbox_mails.py` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L192 (Đúng) | Pass |
| V2-170-WB-02 | P2 | `test_c2_loop_without_progress` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_170_send_outbox_mails.py` | L186→L187 (lặp); L186→L194 (thoát vòng lặp); L191→L186 (Sai) | Pass |
