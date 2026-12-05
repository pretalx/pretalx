# V2-029 · `i18n_string` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/utils.py` (dòng 43–67)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_029_i18n_string.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'lặp'}, {'from': 'B10', 'to': 'B13', 'label': 'thoát vòng lặp'}, {'from': 'B11', 'to': 'B10', 'label': 'Sai'}, {'from': 'B11', 'to': 'B12', 'label': 'Đúng'}, {'from': 'B12', 'to': 'B10', 'label': ''}, {'from': 'B13', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B9', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-029-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 10 → 11 → 12 → 11 → 14 → 12 → 11 → 12 → 13 → EXIT` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L61 (Sai); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) |
| P2 | V2-029-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 11 → 12 → 11 → 14 → 12 → 11 → 12 → 13 → EXIT` | L51→L53 (Sai); L55→L56 (Đúng); L57→L58 (Đúng); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) |
| P3 | V2-029-WB-03 | `START → 1 → 2 → EXIT` | L51→L52 (Đúng) |
| P4 | V2-029-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 11 → 14 → EXIT` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L60 (Đúng); L63→L67 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-029-WB-01 | P1 | `test_c2_L55_false_L57_false_L59_false_dict_with_existing_and_missing` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_029_i18n_string.py` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L61 (Sai); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) | Pass |
| V2-029-WB-02 | P2 | `test_c2_L51_false_L55_true_L57_true_L63_loop_L64_true_and_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_029_i18n_string.py` | L51→L53 (Sai); L55→L56 (Đúng); L57→L58 (Đúng); L63→L64 (lặp); L63→L67 (thoát vòng lặp); L64→L63 (Sai); L64→L65 (Đúng) | Pass |
| V2-029-WB-03 | P3 | `test_c2_L51_true_lazy_i18n_string` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_029_i18n_string.py` | L51→L52 (Đúng) | Pass |
| V2-029-WB-04 | P4 | `test_c2_L55_false_L57_false_L59_true_L63_exit_zero` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_029_i18n_string.py` | L51→L53 (Sai); L55→L57 (Sai); L57→L59 (Sai); L59→L60 (Đúng); L63→L67 (thoát vòng lặp) | Pass |
