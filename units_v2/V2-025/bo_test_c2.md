# V2-025 · `TableExportViewData.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 162–190)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_025_TableExportViewData_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': ''}, {'from': 'B11', 'to': 'B12', 'label': 'Đúng'}, {'from': 'B11', 'to': 'B13', 'label': 'Sai'}, {'from': 'B12', 'to': 'EXIT', 'label': ''}, {'from': 'B13', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B9', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': 'lặp'}, {'from': 'B6', 'to': 'B9', 'label': 'thoát vòng lặp'}, {'from': 'B7', 'to': 'B6', 'label': 'Sai'}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B8', 'to': 'B6', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-025-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 8 → 11 → 9 → 8 → 9 → 10 → 11 → 12 → 13 → 15 → EXIT` | L167→L169 (Sai); L170→L172 (Sai); L176→L177 (Đúng); L177→L178 (lặp); L177→L183 (thoát vòng lặp); L178→L177 (Sai); L178→L182 (Đúng); L183→L184 (Đúng); L188→L190 (Sai) |
| P2 | V2-025-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 11 → 13 → 14 → EXIT` | L167→L169 (Sai); L170→L172 (Sai); L176→L183 (Sai); L183→L188 (Sai); L188→L189 (Đúng) |
| P3 | V2-025-WB-03 | `START → 1 → 3 → 4 → 5 → EXIT` | L167→L169 (Sai); L170→L171 (Đúng) |
| P4 | V2-025-WB-04 | `START → 1 → 2 → EXIT` | L167→L168 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-025-WB-01 | P1 | `test_c2_L176_true_L177_loop_L178_true_and_false_L183_true_L188_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_025_TableExportViewData_get.py` | L167→L169 (Sai); L170→L172 (Sai); L176→L177 (Đúng); L177→L178 (lặp); L177→L183 (thoát vòng lặp); L178→L177 (Sai); L178→L182 (Đúng); L183→L184 (Đúng); L188→L190 (Sai) | Pass |
| V2-025-WB-02 | P2 | `test_c2_L176_false_L183_false_L188_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_025_TableExportViewData_get.py` | L167→L169 (Sai); L170→L172 (Sai); L176→L183 (Sai); L183→L188 (Sai); L188→L189 (Đúng) | Pass |
| V2-025-WB-03 | P3 | `test_c2_L167_false_L170_true_no_list_url` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_025_TableExportViewData_get.py` | L167→L169 (Sai); L170→L171 (Đúng) | Pass |
| V2-025-WB-04 | P4 | `test_c2_L167_true_cannot_export` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_025_TableExportViewData_get.py` | L167→L168 (Đúng) | Pass |
