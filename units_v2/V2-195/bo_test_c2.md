# V2-195 · `ReviewCountFilter.filter` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 343–349)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_195_ReviewCountFilter_filter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B5', 'label': ''}, {'from': 'B5', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-195-WB-01 | `START → 1 → 3 → 5 → EXIT` | L345→L347 (Sai); L347→L349 (Sai) |
| P2 | V2-195-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L345→L346 (Đúng); L347→L348 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-195-WB-01 | P1 | `test_review_count_filter_both_false_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_195_ReviewCountFilter_filter.py` | L345→L347 (Sai); L347→L349 (Sai) | Pass |
| V2-195-WB-02 | P2 | `test_review_count_filter_both_true_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_195_ReviewCountFilter_filter.py` | L345→L346 (Đúng); L347→L348 (Đúng) | Pass |
