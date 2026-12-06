# V2-100 · `get_option_count_help_text` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/question.py` (dòng 11–28)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_100_get_option_count_help_text.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-100-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) |
| P2 | V2-100-WB-02 | `START → 1 → 3 → 4 → 8 → 9 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) |
| P3 | V2-100-WB-03 | `START → 1 → 3 → 4 → 8 → 10 → EXIT` | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) |
| P4 | V2-100-WB-04 | `START → 1 → 2 → EXIT` | L12→L13 (Đúng) |
| P5 | V2-100-WB-05 | `START → 1 → 3 → 4 → 5 → 7 → EXIT` | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-100-WB-01 | P1 | `test_get_option_count_help_text_branches[-2-2-Please select exactly 2 options.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_100_get_option_count_help_text.py` | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) | Pass |
| V2-100-WB-02 | P2 | `test_get_option_count_help_text_branches[-2-None-Please select at least 2 options.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_100_get_option_count_help_text.py` | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) | Pass |
| V2-100-WB-03 | P3 | `test_get_option_count_help_text_branches[-None-4-Please select at most 4 options.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_100_get_option_count_help_text.py` | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) | Pass |
| V2-100-WB-04 | P4 | `test_get_option_count_help_text_branches[Base help-0-0-Base help]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_100_get_option_count_help_text.py` | L12→L13 (Đúng) | Pass |
| V2-100-WB-05 | P5 | `test_get_option_count_help_text_branches[Base help-1-3-Base help Please select between 1 and 3 options.]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_100_get_option_count_help_text.py` | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) | Pass |
