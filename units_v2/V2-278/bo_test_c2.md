# V2-278 · `OrgaTableMixin.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 744–754)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_278_OrgaTableMixin_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-278-WB-01 | `START → 1 → 2 → EXIT` | L746→L751 (Đúng) |
| P2 | V2-278-WB-02 | `START → 1 → 3 → EXIT` | L746→L754 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-278-WB-01 | P1 | `test_c2_branch_L746_L751_table_has_page` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_278_OrgaTableMixin_get_context_data.py` | L746→L751 (Đúng) | Pass |
| V2-278-WB-02 | P2 | `test_c2_branch_L746_L754_table_missing_or_unpaginated` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_278_OrgaTableMixin_get_context_data.py` | L746→L754 (Sai) | Pass |
