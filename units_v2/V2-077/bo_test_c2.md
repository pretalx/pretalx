# V2-077 · `PretalxTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 133–161)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_077_PretalxTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-077-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 9 → EXIT` | L149→L151 (Sai); L151→L153 (Sai); L155→L159 (Sai); L160→thoát hàm (Sai) |
| P2 | V2-077-WB-02 | `START → 1 → 2 → 3 → 4 → 6 → 8 → 9 → 10 → EXIT` | L149→L150 (Đúng); L151→L152 (Đúng); L155→L159 (Sai); L160→L161 (Đúng) |
| P3 | V2-077-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L149→L151 (Sai); L151→L153 (Sai); L155→L156 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-077-WB-01 | P1 | `test_V2_077_C2_all_false_branches_for_permissions_and_order_by` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_077_PretalxTable___init.py` | L149→L151 (Sai); L151→L153 (Sai); L155→L159 (Sai); L160→thoát hàm (Sai) | Pass |
| V2-077-WB-02 | P2 | `test_V2_077_C2_all_true_branches_except_improperly_configured` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_077_PretalxTable___init.py` | L149→L150 (Đúng); L151→L152 (Đúng); L155→L159 (Sai); L160→L161 (Đúng) | Pass |
| V2-077-WB-03 | P3 | `test_V2_077_C2_branch_default_columns_none_raises` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_077_PretalxTable___init.py` | L149→L151 (Sai); L151→L153 (Sai); L155→L156 (Đúng) | Pass |
