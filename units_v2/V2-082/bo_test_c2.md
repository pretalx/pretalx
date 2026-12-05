# V2-082 · `MailTemplateForm.grouped_placeholders` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 35–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_082_MailTemplateForm_grouped_placeholders.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B10', 'label': 'thoát vòng lặp'}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'lặp'}, {'from': 'B6', 'to': 'B9', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B6', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B8', 'to': 'B2', 'label': ''}, {'from': 'B9', 'to': 'B2', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-082-WB-01 | `START → 1 → 2 → 1 → 9 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 8 → 6 → 5 → 6 → 7 → EXIT` | L39→L40 (lặp); L39→L49 (thoát vòng lặp); L40→L41 (Đúng); L40→L42 (Sai); L43→L44 (lặp); L43→L48 (thoát vòng lặp); L44→L43 (Sai); L44→L45 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-082-WB-01 | P1 | `test_V2_082_C2_all_branches_visible_invisible_match_and_else` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_082_MailTemplateForm_grouped_placeholders.py` | L39→L40 (lặp); L39→L49 (thoát vòng lặp); L40→L41 (Đúng); L40→L42 (Sai); L43→L44 (lặp); L43→L48 (thoát vòng lặp); L44→L43 (Sai); L44→L45 (Đúng) | Pass |
