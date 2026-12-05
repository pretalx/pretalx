# V2-179 · `MailDelete.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 250–276)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_179_MailDelete_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'lặp'}, {'from': 'B3', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B4', 'to': 'B3', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-179-WB-01 | `START → 1 → 3 → 4 → 3 → 5 → EXIT` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) |
| P2 | V2-179-WB-02 | `START → 1 → 2 → EXIT` | L253→L254 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-179-WB-01 | P1 | `test_V2_179_C2_02_one_mail_loop_enter_and_exit` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_179_MailDelete_post.py` | L253→L261 (Sai); L261→L262 (lặp); L261→L265 (thoát vòng lặp) | Pass |
| V2-179-WB-02 | P2 | `test_V2_179_C2_01_empty_mails_true_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_179_MailDelete_post.py` | L253→L254 (Đúng) | Pass |
