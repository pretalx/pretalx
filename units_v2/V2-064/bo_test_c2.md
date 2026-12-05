# V2-064 · `SubmissionTable.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 349–366)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_064_SubmissionTable___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B10', 'to': 'EXIT', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': 'Đúng'}, {'from': 'B7', 'to': 'B9', 'label': 'Sai'}, {'from': 'B8', 'to': 'B9', 'label': ''}, {'from': 'B9', 'to': 'B10', 'label': 'Đúng'}, {'from': 'B9', 'to': 'EXIT', 'label': 'Sai'}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-064-WB-01 | `START → 1 → 3 → 4 → 6 → 8 → 10 → EXIT` | L352→L356 (Sai); L359→L361 (Sai); L361→L363 (Sai); L363→L365 (Sai); L365→thoát hàm (Sai) |
| P2 | V2-064-WB-02 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L352→L353 (Đúng); L359→L360 (Đúng); L361→L362 (Đúng); L363→L364 (Đúng); L365→L366 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-064-WB-01 | P1 | `test_c2_all_false_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_064_SubmissionTable___init.py` | L352→L356 (Sai); L359→L361 (Sai); L361→L363 (Sai); L363→L365 (Sai); L365→thoát hàm (Sai) | Pass |
| V2-064-WB-02 | P2 | `test_c2_all_true_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_064_SubmissionTable___init.py` | L352→L353 (Đúng); L359→L360 (Đúng); L361→L362 (Đúng); L363→L364 (Đúng); L365→L366 (Đúng) | Pass |
