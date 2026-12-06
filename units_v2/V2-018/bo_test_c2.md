# V2-018 · `Answer.answer_string` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/models/question.py` (dòng 533–556)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_018_Answer_answer_string.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 20`, `E = 27`, `V(G) = 9`, `C2 = 16/16 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-018-WB-01 | `START → 1 → 3 → 9 → 10 → 11 → 12 → 11 → 13 → 14 → 13 → 15 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) |
| P2 | V2-018-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) |
| P3 | V2-018-WB-03 | `START → 1 → 3 → 9 → 16 → 17 → 16 → 18 → EXIT` | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) |
| P4 | V2-018-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) |
| P5 | V2-018-WB-05 | `START → 1 → 3 → 4 → 5 → EXIT` | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) |
| P6 | V2-018-WB-06 | `START → 1 → 2 → EXIT` | L534→L535 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-018-WB-01 | P1 | `test_answer_string_date_and_datetime_variants` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) | Pass |
| V2-018-WB-02 | P2 | `test_answer_string_boolean_variant[False-No]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) | Pass |
| V2-018-WB-03 | P3 | `test_answer_string_file_and_choice_variants` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) | Pass |
| V2-018-WB-04 | P4 | `test_answer_string_boolean_variant[None-]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) | Pass |
| V2-018-WB-05 | P5 | `test_answer_string_boolean_variant[True-Yes]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) | Pass |
| V2-018-WB-06 | P6 | `test_answer_string_text_variants[number-42-42]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_018_Answer_answer_string.py` | L534→L535 (Đúng) | Pass |
