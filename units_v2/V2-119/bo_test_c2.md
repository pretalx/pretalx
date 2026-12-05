# V2-119 · `FontSelect.create_option` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 130–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_119_FontSelect_create_option.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B4', 'label': 'Sai'}, {'from': 'B2', 'to': 'B3', 'label': 'Đúng'}, {'from': 'B2', 'to': 'B6', 'label': 'Sai'}, {'from': 'B3', 'to': 'B6', 'label': ''}, {'from': 'B4', 'to': 'B5', 'label': 'Đúng'}, {'from': 'B4', 'to': 'B6', 'label': 'Sai'}, {'from': 'B5', 'to': 'B6', 'label': ''}, {'from': 'B6', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-119-WB-01 | `START → 1 → 5 → 7 → EXIT` | L136→L141 (Sai); L141→L143 (Sai) |
| P2 | V2-119-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L136→L137 (Đúng); L139→L140 (Đúng) |
| P3 | V2-119-WB-03 | `START → 1 → 5 → 6 → EXIT` | L136→L141 (Sai); L141→L142 (Đúng) |
| P4 | V2-119-WB-04 | `START → 1 → 2 → 3 → 7 → EXIT` | L136→L137 (Đúng); L139→L143 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-119-WB-01 | P1 | `test_c2_else_no_default_or_unknown_value` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_119_FontSelect_create_option.py` | L136→L141 (Sai); L141→L143 (Sai) | Pass |
| V2-119-WB-02 | P2 | `test_c2_value_in_fonts_with_sample` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_119_FontSelect_create_option.py` | L136→L137 (Đúng); L139→L140 (Đúng) | Pass |
| V2-119-WB-03 | P3 | `test_c2_empty_value_with_default_font` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_119_FontSelect_create_option.py` | L136→L141 (Sai); L141→L142 (Đúng) | Pass |
| V2-119-WB-04 | P4 | `test_c2_value_in_fonts_without_sample` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_119_FontSelect_create_option.py` | L136→L137 (Đúng); L139→L143 (Sai) | Pass |
