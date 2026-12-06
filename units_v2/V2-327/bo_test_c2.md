# V2-327 · `CfPQuestionRemind.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_327_CfPQuestionRemind_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-327-WB-01 | `START → 1 → 2 → 5 → EXIT` | L599→L618 (thoát vòng lặp) |
| P2 | V2-327-WB-02 | `START → 1 → 2 → 3 → 2 → 5 → EXIT ; START → 1 → 2 → 3 → 4 → 2 → 5 → EXIT` | L599→L600 (lặp); L599→L618 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-327-WB-01 | P1 | `test_v2_327_c2_loop_zero_iterations` | missing_mock = MagicMock(); save_draft_mock = MagicMock(); view = CfPQuestionRemind.__new__(CfPQuestionRemind) (+2 thiết lập) | assert view.form_valid(form) == 'OK'; form.get_question_queryset.assert_called_once_with(); missing_mock.assert_not_called() (+1 assert) | L599→L618 (thoát vòng lặp) | Pass |
| V2-327-WB-02 | P2 | `test_v2_327_c2_loop_multiple_iterations_both_missing_branches` | q1 = SimpleNamespace(question='Question 1'); p1 = SimpleNamespace(effective_locale='en'); p2 = SimpleNamespace(effective_locale='de') (+4 thiết lập) | assert view.form_valid(form) == 'OK'; save_draft_mock.assert_called_once_with('MAIL', to_speakers=[p2]) | L599→L600 (lặp); L599→L618 (thoát vòng lặp) | Pass |
