# V2-063 · `CfPForm.clean_count_length_in` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_063_CfPForm_clean_count_length_in.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B10', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'lặp'}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B3', 'label': ''}, {'from': 'B6', 'to': 'B7', 'label': 'Đúng'}, {'from': 'B6', 'to': 'B8', 'label': 'Sai'}, {'from': 'B7', 'to': 'B3', 'label': ''}, {'from': 'B8', 'to': 'B3', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': 'Đúng'}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-063-WB-01 | `START → 1 → 3 → 4 → 3 → 12 → 4 → 5 → 4 → 6 → 7 → 8 → 7 → 9 → 10 → 3 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) |
| P2 | V2-063-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → 11 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) |
| P3 | V2-063-WB-03 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-063-WB-01 | P1 | `test_c2_chars_multiple_fields_skip_and_valid` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_063_CfPForm_clean_count_length_in.py` | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) | Pass |
| V2-063-WB-02 | P2 | `test_c2_chars_length_exceeds_raises_validation_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_063_CfPForm_clean_count_length_in.py` | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) | Pass |
| V2-063-WB-03 | P3 | `test_c2_non_chars_returns_immediately` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_063_CfPForm_clean_count_length_in.py` | L105→L106 (Đúng) | Pass |
