# U027 · `QuestionColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 527–557)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U027_QuestionColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 25`, `E = 34`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U027-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 11 → 8 → 9 → 8 → 10 → 11 → 12 → 11 → 18 → 12 → 14 → 12 → 15 → 16 → 15 → 17 → 18 → 19 → 18 → 23 → 21 → 22 → 21 → 23 → EXIT` | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U027-WB-01 | P1 | Kịch bản dựng trong test: question column value variants | assert eval_answer(None) is None; assert eval_answer(mc_answer) == ["A", "B"]; assert eval_answer(bool_answer) is True; … (+10 assert) | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) | Pass |
