# V2-303 · `queued_mail_filters` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/filters.py` (dòng 58–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_303_queued_mail_filters.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-303-WB-01 | `START → 1 → 3 → EXIT` | L60→L69 (Sai) |
| P2 | V2-303-WB-02 | `START → 1 → 2 → EXIT` | L60→L61 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-303-WB-01 | P1 | `test_V2_303_C2_branch_L60_false_sent_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_303_queued_mail_filters.py` | L60→L69 (Sai) | Pass |
| V2-303-WB-02 | P2 | `test_V2_303_C2_branch_L60_true_not_sent` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_303_queued_mail_filters.py` | L60→L61 (Đúng) | Pass |
