# V2-261 · `BooleanFilter.selected_values` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 395–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_261_BooleanFilter_selected_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-261-WB-01 | `START → 1 → 2 → EXIT` | L396→L397 (Đúng) |
| P2 | V2-261-WB-02 | `START → 1 → 3 → EXIT` | L396→L398 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-261-WB-01 | P1 | `test_V2_261_c2_value_is_none` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_261_BooleanFilter_selected_values.py` | L396→L397 (Đúng) | Pass |
| V2-261-WB-02 | P2 | `test_V2_261_c2_value_not_none_true_and_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_261_BooleanFilter_selected_values.py` | L396→L398 (Sai) | Pass |
