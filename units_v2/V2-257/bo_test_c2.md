# V2-257 · `TemplateColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 218–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_257_TemplateColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-257-WB-01 | `START → 1 → 3 → EXIT` | L220→L222 (Sai) |
| P2 | V2-257-WB-02 | `START → 1 → 2 → EXIT` | L220→L221 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-257-WB-01 | P1 | `test_template_column_value_differs_from_placeholder_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_257_TemplateColumn_value.py` | L220→L222 (Sai) | Pass |
| V2-257-WB-02 | P2 | `test_template_column_value_equals_placeholder_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_257_TemplateColumn_value.py` | L220→L221 (Đúng) | Pass |
