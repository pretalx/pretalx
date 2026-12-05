# V2-097 · `AccessCodeSendForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/forms/access_code.py` (dòng 58–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_097_AccessCodeSendForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-097-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 10 → EXIT` | L70→L78 (Sai); L79→L87 (Sai); L87→L88 (Đúng); L91→L100 (Sai) |
| P2 | V2-097-WB-02 | `START → 1 → 2 → 4 → 5 → 6 → 8 → 9 → EXIT` | L70→L71 (Đúng); L79→L80 (Đúng); L87→L91 (Sai); L91→L92 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-097-WB-01 | P1 | `test_c2_L70_false_L79_false_L87_true_L91_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_097_AccessCodeSendForm___init.py` | L70→L78 (Sai); L79→L87 (Sai); L87→L88 (Đúng); L91→L100 (Sai) | Pass |
| V2-097-WB-02 | P2 | `test_c2_L70_true_L79_true_L87_false_L91_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_097_AccessCodeSendForm___init.py` | L70→L71 (Đúng); L79→L80 (Đúng); L87→L91 (Sai); L91→L92 (Đúng) | Pass |
