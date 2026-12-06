# V2-192 · `question_answer_summary` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/question.py` (dòng 211–241)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_192_question_answer_summary.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-192-WB-01 | `START → 1 → 3 → 4 → EXIT` | L219→L226 (không khớp); L226→L227 (khớp) |
| P2 | V2-192-WB-02 | `START → 1 → 2 → EXIT` | L219→L220 (khớp) |
| P3 | V2-192-WB-03 | `START → 1 → 3 → 5 → EXIT` | L219→L226 (không khớp); L226→L228 (không khớp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-192-WB-01 | P1 | `test_V2_192_C2_02_file_matches_second_case_loop_0_1_2` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_192_question_answer_summary.py` | L219→L226 (không khớp); L226→L227 (khớp) | Pass |
| V2-192-WB-02 | P2 | `test_V2_192_C2_01_choices_and_multiple_match_first_case` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_192_question_answer_summary.py` | L219→L220 (khớp) | Pass |
| V2-192-WB-03 | P3 | `test_V2_192_C2_03_other_variant_matches_wildcard_case` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_192_question_answer_summary.py` | L219→L226 (không khớp); L226→L228 (không khớp) | Pass |
