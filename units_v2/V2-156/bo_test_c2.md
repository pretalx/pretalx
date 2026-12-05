# V2-156 · `FunctionOrderMixin.apply_function_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 87–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B6', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B2', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-156-WB-01 | `START → 1 → 6 → 1 → 2 → 3 → 5 → EXIT` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L102 (Sai) |
| P2 | V2-156-WB-02 | `START → 1 → 6 → 1 → 2 → 3 → 4 → EXIT` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L101 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-156-WB-01 | P1 | `test_c2_l100_false_ascending_single_iteration` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_156_FunctionOrderMixin_apply_function_ordering.py` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L102 (Sai) | Pass |
| V2-156-WB-02 | P2 | `test_c2_l100_true_descending_multiple_iterations` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_156_FunctionOrderMixin_apply_function_ordering.py` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L101 (Đúng) | Pass |
