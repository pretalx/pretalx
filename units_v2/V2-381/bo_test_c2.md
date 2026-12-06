# V2-381 · `replace_question_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_381_replace_question_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-381-WB-01 | `START → 1 → 2 → EXIT` | L38→thoát hàm (thoát vòng lặp) |
| P2 | V2-381-WB-02 | `START → 1 → 2 → 3 → 2 → EXIT` | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-381-WB-01 | P1 | `test_V2_381_C2_L38_loop_zero_times` | entered = _patch_atomic(monkeypatch); question, delete_mock, create_mock = _make_question() | assert replace_question_options(question=question, options_data=[]) is None; assert entered == ['enter', 'exit']; delete_mock.assert_called_once_with() (+1 assert) | L38→thoát hàm (thoát vòng lặp) | Pass |
| V2-381-WB-02 | P2 | `test_V2_381_C2_L38_loop_multiple_times` | entered = _patch_atomic(monkeypatch); question, delete_mock, create_mock = _make_question() | assert replace_question_options(question=question, options_data=[{'answer': 'Opt1'}, {'answer': 'Opt2', 'posi…; assert entered == ['enter', 'exit']; delete_mock.assert_called_once_with() (+1 assert) | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) | Pass |
