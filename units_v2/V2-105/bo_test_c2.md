# V2-105 · `get_language_scores` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/management/commands/update_translation_percentages.py` (dòng 14–37)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_105_get_language_scores.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = [{'from': 'B1', 'to': 'B2', 'label': ''}, {'from': 'B2', 'to': 'B3', 'label': 'lặp'}, {'from': 'B2', 'to': 'B8', 'label': 'thoát vòng lặp'}, {'from': 'B3', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B3', 'to': 'B5', 'label': 'Sai'}, {'from': 'B4', 'to': 'B2', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B2', 'label': ''}, {'from': 'B7', 'to': 'B2', 'label': ''}, {'from': 'B8', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-105-WB-01 | `START → 1 → 2 → 1 → 8 → 2 → 3 → 2 → 4 → 5 → 6 → 5 → 7 → EXIT` | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-105-WB-01 | P1 | `test_c2_all_branches_en_missing_mo_and_valid_po` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_105_get_language_scores.py` | L21→L22 (lặp); L21→L37 (thoát vòng lặp); L22→L23 (Đúng); L22→L25 (Sai); L27→L28 (Đúng); L27→L30 (Sai) | Pass |
