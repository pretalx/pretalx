# V2-327 · `CfPQuestionRemind.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 594–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_327_CfPQuestionRemind_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B5', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B2', 'label': ''}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-327-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L599→L600 (lặp); L599→L618 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-327-WB-01 | P1 | `test_v2_327_c2_loop_multiple_iterations_both_missing_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_327_CfPQuestionRemind_form_valid.py` | L599→L600 (lặp); L599→L618 (thoát vòng lặp) | Pass |
