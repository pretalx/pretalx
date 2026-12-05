# V2-300 · `Recipient.get_display_name` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/recipient.py` (dòng 45–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_300_Recipient_get_display_name.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-300-WB-01 | `START → 1 → 3 → EXIT` | L47→L49 (Sai) |
| P2 | V2-300-WB-02 | `START → 1 → 2 → EXIT` | L47→L48 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-300-WB-01 | P1 | `test_V2_300_C2_branch_L47_false_event_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_300_Recipient_get_display_name.py` | L47→L49 (Sai) | Pass |
| V2-300-WB-02 | P2 | `test_V2_300_C2_branch_L47_true_fallback_user` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_300_Recipient_get_display_name.py` | L47→L48 (Đúng) | Pass |
