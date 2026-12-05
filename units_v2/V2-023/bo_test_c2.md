# V2-023 · `AddSpeakerForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/submission.py` (dòng 187–215)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_023_AddSpeakerForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B7', 'label': 'Sai'}, {'from': 'B10', 'to': 'B11', 'label': 'Đúng'}, {'from': 'B10', 'to': 'B14', 'label': 'Sai'}, {'from': 'B11', 'to': 'B14', 'label': ''}, {'from': 'B12', 'to': 'B13', 'label': 'Đúng'}, {'from': 'B12', 'to': 'B14', 'label': 'Sai'}, {'from': 'B13', 'to': 'B14', 'label': ''}, {'from': 'B14', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B6', 'label': 'Sai'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B6', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'B12', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-023-WB-01 | `START → 1 → 7 → 9 → 10 → 14 → EXIT` | L190→L203 (Sai); L203→L205 (Sai); L205→L206 (Đúng); L206→L215 (Sai) |
| P2 | V2-023-WB-02 | `START → 1 → 2 → 3 → 5 → EXIT` | L190→L191 (Đúng); L191→L192 (Đúng); L192→L200 (Sai) |
| P3 | V2-023-WB-03 | `START → 1 → 7 → 8 → 9 → 10 → 11 → EXIT` | L190→L203 (Sai); L203→L204 (Đúng); L205→L206 (Đúng); L206→L207 (Đúng) |
| P4 | V2-023-WB-04 | `START → 1 → 7 → 9 → 12 → 14 → EXIT` | L190→L203 (Sai); L203→L205 (Sai); L205→L208 (Sai); L208→L215 (Sai) |
| P5 | V2-023-WB-05 | `START → 1 → 2 → 6 → EXIT` | L190→L191 (Đúng); L191→L201 (Sai) |
| P6 | V2-023-WB-06 | `START → 1 → 2 → 3 → 4 → EXIT` | L190→L191 (Đúng); L191→L192 (Đúng); L192→L193 (Đúng) |
| P7 | V2-023-WB-07 | `START → 1 → 7 → 9 → 12 → 13 → EXIT` | L190→L203 (Sai); L203→L205 (Sai); L205→L208 (Sai); L208→L209 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-023-WB-01 | P1 | `test_c2_L190_false_L203_false_L205_true_L206_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L203 (Sai); L203→L205 (Sai); L205→L206 (Đúng); L206→L215 (Sai) | Pass |
| V2-023-WB-02 | P2 | `test_c2_L190_true_L191_true_L192_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L191 (Đúng); L191→L192 (Đúng); L192→L200 (Sai) | Pass |
| V2-023-WB-03 | P3 | `test_c2_L190_false_L203_true_L205_true_L206_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L203 (Sai); L203→L204 (Đúng); L205→L206 (Đúng); L206→L207 (Đúng) | Pass |
| V2-023-WB-04 | P4 | `test_c2_L205_false_L208_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L203 (Sai); L203→L205 (Sai); L205→L208 (Sai); L208→L215 (Sai) | Pass |
| V2-023-WB-05 | P5 | `test_c2_L190_true_L191_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L191 (Đúng); L191→L201 (Sai) | Pass |
| V2-023-WB-06 | P6 | `test_c2_L190_true_L191_true_L192_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L191 (Đúng); L191→L192 (Đúng); L192→L193 (Đúng) | Pass |
| V2-023-WB-07 | P7 | `test_c2_L205_false_L208_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_023_AddSpeakerForm_clean.py` | L190→L203 (Sai); L203→L205 (Sai); L205→L208 (Sai); L208→L209 (Đúng) | Pass |
