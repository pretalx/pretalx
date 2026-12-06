# V2-119 · `FontSelect.create_option` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 130–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_119_FontSelect_create_option.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-119-WB-01 | `START → 1 → 2 → 3 → 6 → EXIT` | L136→L137 (Đúng); L139→L140 (Đúng) |
| P2 | V2-119-WB-02 | `START → 1 → 2 → 6 → EXIT` | L136→L137 (Đúng); L139→L143 (Sai) |
| P3 | V2-119-WB-03 | `START → 1 → 4 → 5 → 6 → EXIT` | L136→L141 (Sai); L141→L142 (Đúng) |
| P4 | V2-119-WB-04 | `START → 1 → 4 → 6 → EXIT` | L136→L141 (Sai); L141→L143 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-119-WB-01 | P1 | `test_c2_value_in_fonts_with_sample` | widget = FontSelect(fonts={'Inter': {'sample': 'Sample text'}}); option = widget.create_option('font', 'Inter', 'Inter', False, 0) | assert option['attrs']['data-font-family'] == 'Inter'; assert option['attrs']['data-font-sample'] == 'Sample text' | L136→L137 (Đúng); L139→L140 (Đúng) | Pass |
| V2-119-WB-02 | P2 | `test_c2_value_in_fonts_without_sample` | widget = FontSelect(fonts={'Inter': {}}); option = widget.create_option('font', 'Inter', 'Inter', False, 0) | assert option['attrs']['data-font-family'] == 'Inter'; assert 'data-font-sample' not in option['attrs'] | L136→L137 (Đúng); L139→L143 (Sai) | Pass |
| V2-119-WB-03 | P3 | `test_c2_empty_value_with_default_font` | widget = FontSelect(fonts={'Inter': {}}, default_font='Lato'); option = widget.create_option('font', '', 'Default', False, 0) | assert option['attrs']['data-font-family'] == 'Lato' | L136→L141 (Sai); L141→L142 (Đúng) | Pass |
| V2-119-WB-04 | P4 | `test_c2_else_no_default_or_unknown_value` | widget_no_default = FontSelect(fonts={}, default_font=None); widget_unknown = FontSelect(fonts={'Inter': {}}, default_font='Lato') | assert 'data-font-family' not in widget_no_default.create_option('font', '', 'Default', False, 0)['attrs']; assert 'data-font-family' not in widget_unknown.create_option('font', 'Other', 'Other', False, 1)['attrs'] | L136→L141 (Sai); L141→L143 (Sai) | Pass |
