# V2-024 · `CfPEditorField.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 1301–1345)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_024_CfPEditorField_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': ''}, {'from': 'B11', 'to': 'B12', 'label': 'Đúng'}, {'from': 'B11', 'to': 'B13', 'label': 'Sai'}, {'from': 'B12', 'to': 'B13', 'label': ''}, {'from': 'B13', 'to': 'B14', 'label': 'Đúng'}, {'from': 'B13', 'to': 'B15', 'label': 'Sai'}, {'from': 'B14', 'to': 'B15', 'label': ''}, {'from': 'B15', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B11', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-024-WB-01 | `START → 1 → 3 → 5 → 6 → 8 → 10 → 12 → 14 → 16 → EXIT` | L1307→L1316 (Sai); L1316→L1319 (Sai); L1321→L1325 (Sai); L1325→L1329 (Sai); L1329→L1331 (Sai); L1331→L1333 (Sai); L1333→L1336 (Sai) |
| P2 | V2-024-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → EXIT` | L1307→L1316 (Sai); L1316→L1317 (Đúng); L1321→L1322 (Đúng); L1325→L1326 (Đúng); L1329→L1330 (Đúng); L1331→L1332 (Đúng); L1333→L1334 (Đúng) |
| P3 | V2-024-WB-03 | `START → 1 → 2 → EXIT` | L1307→L1308 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-024-WB-01 | P1 | `test_c2_all_optional_branches_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_024_CfPEditorField_post.py` | L1307→L1316 (Sai); L1316→L1319 (Sai); L1321→L1325 (Sai); L1325→L1329 (Sai); L1329→L1331 (Sai); L1331→L1333 (Sai); L1333→L1336 (Sai) | Pass |
| V2-024-WB-02 | P2 | `test_c2_all_optional_branches_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_024_CfPEditorField_post.py` | L1307→L1316 (Sai); L1316→L1317 (Đúng); L1321→L1322 (Đúng); L1325→L1326 (Đúng); L1329→L1330 (Đúng); L1331→L1332 (Đúng); L1333→L1334 (Đúng) | Pass |
| V2-024-WB-03 | P3 | `test_c2_L1307_true_invalid_form` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_024_CfPEditorField_post.py` | L1307→L1308 (Đúng) | Pass |
