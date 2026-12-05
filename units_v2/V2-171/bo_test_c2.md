# V2-171 · `delivery_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 198–207)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_171_delivery_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-171-WB-01 | `START → 1 → 3 → 4 → 6 → EXIT` | L202→L204 (Sai); L205→L207 (Sai) |
| P2 | V2-171-WB-02 | `START → 1 → 2 → EXIT` | L202→L203 (Đúng) |
| P3 | V2-171-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L202→L204 (Sai); L205→L206 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-171-WB-01 | P1 | `test_c2_branch_signature_with_prefix` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_171_delivery_text.py` | L202→L204 (Sai); L205→L207 (Sai) | Pass |
| V2-171-WB-02 | P2 | `test_c2_branch_no_event_or_empty_signature` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_171_delivery_text.py` | L202→L203 (Đúng) | Pass |
| V2-171-WB-03 | P3 | `test_c2_branch_signature_without_prefix` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_171_delivery_text.py` | L202→L204 (Sai); L205→L206 (Đúng) | Pass |
