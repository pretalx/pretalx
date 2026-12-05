# V2-121 · `ReviewAssignment.get_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 892–915)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_121_ReviewAssignment_get_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B4', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B8', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B8', 'label': ''}, {'from': 'B7', 'to': 'B8', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-121-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 8 → EXIT` | L893→L896 (Sai); L898→L899 (Đúng); L900→L905 (Sai) |
| P2 | V2-121-WB-02 | `START → 1 → 2 → 4 → 5 → 6 → 7 → EXIT` | L893→L894 (Đúng); L898→L899 (Đúng); L900→L901 (Đúng) |
| P3 | V2-121-WB-03 | `START → 1 → 3 → 4 → 9 → EXIT` | L893→L896 (Sai); L898→L908 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-121-WB-01 | P1 | `test_c2_reviewer_htmx` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_121_ReviewAssignment_get_form.py` | L893→L896 (Sai); L898→L899 (Đúng); L900→L905 (Sai) | Pass |
| V2-121-WB-02 | P2 | `test_c2_submission_htmx` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_121_ReviewAssignment_get_form.py` | L893→L894 (Đúng); L898→L899 (Đúng); L900→L901 (Đúng) | Pass |
| V2-121-WB-03 | P3 | `test_c2_reviewer_non_htmx_post` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_121_ReviewAssignment_get_form.py` | L893→L896 (Sai); L898→L908 (Sai) | Pass |
