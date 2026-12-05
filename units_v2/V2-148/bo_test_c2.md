# V2-148 · `load_img` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 106–121)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_148_load_img.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = [{'from': 'B2', 'to': 'B4', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B5', 'label': 'Sai'}, {'from': 'B3', 'to': 'EXIT', 'label': ''}, {'from': 'B4', 'to': 'B7', 'label': ''}, {'from': 'B5', 'to': 'B6', 'label': 'Đúng'}, {'from': 'B5', 'to': 'B7', 'label': 'Sai'}, {'from': 'B6', 'to': 'B7', 'label': ''}, {'from': 'B7', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-148-WB-01 | `START → 1 → 3 → 4 → EXIT` | L114→L119 (Sai); L119→L120 (Đúng) |
| P2 | V2-148-WB-02 | `START → 1 → 2 → EXIT` | L114→L118 (Đúng) |
| P3 | V2-148-WB-03 | `START → 1 → 3 → 5 → EXIT` | L114→L119 (Sai); L119→L121 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-148-WB-01 | P1 | `test_c2_branch_convert_to_rgb` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_148_load_img.py` | L114→L119 (Sai); L119→L120 (Đúng) | Pass |
| V2-148-WB-02 | P2 | `test_c2_branch_convert_to_rgba` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_148_load_img.py` | L114→L118 (Đúng) | Pass |
| V2-148-WB-03 | P3 | `test_c2_branch_keep_rgb_and_rgba` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_148_load_img.py` | L114→L119 (Sai); L119→L121 (Sai) | Pass |
