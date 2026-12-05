# V2-087 · `ComposeMailBaseView.get_form_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 461–481)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B4', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'lặp'}, {'from': 'B4', 'to': 'B7', 'label': 'thoát vòng lặp'}, {'from': 'B5', 'to': 'B4', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B4', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-087-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 5 → 8 → 6 → 5 → 6 → 7 → EXIT` | L465→L466 (Đúng); L469→L470 (Đúng); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai); L475→L476 (Đúng) |
| P2 | V2-087-WB-02 | `START → 1 → 5 → 8 → EXIT` | L465→L474 (Sai); L474→L477 (thoát vòng lặp) |
| P3 | V2-087-WB-03 | `START → 1 → 2 → 3 → 5 → 6 → 5 → 8 → 6 → 5 → EXIT` | L465→L466 (Đúng); L469→L474 (Sai); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-087-WB-01 | P1 | `test_V2_087_C2_template_found_and_loop_both_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_087_ComposeMailBaseView_get_form_kwargs.py` | L465→L466 (Đúng); L469→L470 (Đúng); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai); L475→L476 (Đúng) | Pass |
| V2-087-WB-02 | P2 | `test_V2_087_C2_no_template_empty_base_fields` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_087_ComposeMailBaseView_get_form_kwargs.py` | L465→L474 (Sai); L474→L477 (thoát vòng lặp) | Pass |
| V2-087-WB-03 | P3 | `test_V2_087_C2_template_not_found` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_087_ComposeMailBaseView_get_form_kwargs.py` | L465→L466 (Đúng); L469→L474 (Sai); L474→L475 (lặp); L474→L477 (thoát vòng lặp); L475→L474 (Sai) | Pass |
