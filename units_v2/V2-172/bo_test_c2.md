# V2-172 · `send_transient` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/send.py` (dòng 111–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_172_send_transient.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-172-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L124→L127 (Sai); L130→L133 (Sai) |
| P2 | V2-172-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L124→L127 (Sai); L130→L131 (Đúng) |
| P3 | V2-172-WB-03 | `START → 1 → 2 → EXIT` | L124→L125 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-172-WB-01 | P1 | `test_c2_branch_broker_exceptions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_172_send_transient.py` | L124→L127 (Sai); L130→L133 (Sai) | Pass |
| V2-172-WB-02 | P2 | `test_c2_branch_empty_recipients` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_172_send_transient.py` | L124→L127 (Sai); L130→L131 (Đúng) | Pass |
| V2-172-WB-03 | P3 | `test_c2_branch_persisted_mail` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_172_send_transient.py` | L124→L125 (Đúng) | Pass |
