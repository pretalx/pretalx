# V2-400 · `validate_non_independent_category_remains` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/validators/review.py` (dòng 18–26)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_400_validate_non_independent_category_remains.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-400-WB-01 | `START → 1 → 2 → EXIT` | L19→L24 (Đúng) |
| P2 | V2-400-WB-02 | `START → 1 → EXIT` | L19→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-400-WB-01 | P1 | `test_c2_branch_L19_to_L24_true_raises_validation_error` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_400_validate_non_independent_category_remains.py` | L19→L24 (Đúng) | Pass |
| V2-400-WB-02 | P2 | `test_c2_branch_L19_to_exit_false_returns_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_400_validate_non_independent_category_remains.py` | L19→thoát hàm (Sai) | Pass |
