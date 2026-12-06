# V2-011 · `QuestionColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 527–557)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_011_QuestionColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 37`, `V(G) = 13`, `C2 = 20/20 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-011-WB-01 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 4 → EXIT ; START → 1 → 3 → 5 → 6 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 5 → 7 → 8 → 10 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 20 → 21 → 22 → 23 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 15 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 16 → 17 → 18 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 12 → 14 → 16 → 18 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 24 → EXIT ; START → 1 → 3 → 5 → 7 → 11 → 19 → 20 → 22 → 24 → EXIT` | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-011-WB-01 | P1 | `test_question_column_value_variants` | tz = dt.timezone(dt.timedelta(hours=2)); event = SimpleNamespace(tz=tz); question = SimpleNamespace(id=7) (+13 thiết lập) | assert eval_answer(None) is None; assert eval_answer(mc_answer) == ['A', 'B']; assert eval_answer(bool_answer) is True (+10 assert) | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) | Pass |
