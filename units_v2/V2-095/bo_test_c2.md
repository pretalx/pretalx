# V2-095 · `submissions_for_reviewer` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 331–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_095_submissions_for_reviewer.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'EXIT', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-095-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 9 → 10 → EXIT` | L332→L334 (Sai); L334→L335 (Đúng); L338→L340 (Sai); L341→L342 (Đúng) |
| P2 | V2-095-WB-02 | `START → 1 → 3 → 5 → 6 → 8 → 9 → 11 → EXIT` | L332→L334 (Sai); L334→L336 (Sai); L338→L340 (Sai); L341→L343 (Sai) |
| P3 | V2-095-WB-03 | `START → 1 → 2 → EXIT` | L332→L333 (Đúng) |
| P4 | V2-095-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L332→L334 (Sai); L334→L336 (Sai); L338→L339 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-095-WB-01 | P1 | `test_c2_L332_false_L334_true_L338_false_L341_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_095_submissions_for_reviewer.py` | L332→L334 (Sai); L334→L335 (Đúng); L338→L340 (Sai); L341→L342 (Đúng) | Pass |
| V2-095-WB-02 | P2 | `test_c2_L334_false_L338_false_L341_false` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_095_submissions_for_reviewer.py` | L332→L334 (Sai); L334→L336 (Sai); L338→L340 (Sai); L341→L343 (Sai) | Pass |
| V2-095-WB-03 | P3 | `test_c2_L332_true_anonymous` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_095_submissions_for_reviewer.py` | L332→L333 (Đúng) | Pass |
| V2-095-WB-04 | P4 | `test_c2_L334_false_L338_true` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_095_submissions_for_reviewer.py` | L332→L334 (Sai); L334→L336 (Sai); L338→L339 (Đúng) | Pass |
