# V2-381 · `replace_question_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/question.py` (dòng 30–39)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_381_replace_question_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'EXIT', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-381-WB-01 | `START → 1 → 2 → 1 → EXIT` | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-381-WB-01 | P1 | `test_V2_381_C2_L38_loop_multiple_times` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_381_replace_question_options.py` | L38→L39 (lặp); L38→thoát hàm (thoát vòng lặp) | Pass |
