# V2-232 · `SubmissionsEditView.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 539–549)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_232_SubmissionsEditView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-232-WB-01 | `START → 1 → 3 → EXIT` | L540→L549 (Sai) |
| P2 | V2-232-WB-02 | `START → 1 → 2 → EXIT` | L540→L541 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-232-WB-01 | P1 | `test_V2_232_C2_branch_L540_false_not_htmx_or_wrong_target` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_232_SubmissionsEditView_get.py` | L540→L549 (Sai) | Pass |
| V2-232-WB-02 | P2 | `test_V2_232_C2_branch_L540_true_htmx_table_content` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_232_SubmissionsEditView_get.py` | L540→L541 (Đúng) | Pass |
