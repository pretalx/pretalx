# V2-011 · `QuestionColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 527–557)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_011_QuestionColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 34`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-011-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 6 → 7 → 6 → 8 → 9 → 8 → 12 → 9 → 10 → 9 → 11 → 12 → 13 → 12 → 19 → 14 → 15 → 14 → 16 → 17 → 16 → 18 → 19 → 20 → 19 → 23 → 21 → 22 → 21 → 23 → EXIT` | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-011-WB-01 | P1 | `test_question_column_value_variants` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_011_QuestionColumn_value.py` | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) | Pass |
