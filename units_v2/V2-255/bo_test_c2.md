# V2-255 · `ColourColumn.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 138–143)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_255_ColourColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = [{'from': 'B1', 'to': 'B2', 'label': 'Đúng'}, {'from': 'B1', 'to': 'B3', 'label': 'Sai'}, {'from': 'B2', 'to': 'B4', 'label': ''}, {'from': 'B3', 'to': 'B4', 'label': ''}, {'from': 'B4', 'to': 'EXIT', 'label': ''}, {'from': 'START', 'to': 'B1', 'label': ''}]`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-255-WB-01 | `START → 1 → 3 → EXIT` | L139→L142 (Sai) |
| P2 | V2-255-WB-02 | `START → 1 → 2 → EXIT` | L139→L140 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-255-WB-01 | P1 | `test_colour_column_render_fallback_record_color_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_255_ColourColumn_render.py` | L139→L142 (Sai) | Pass |
| V2-255-WB-02 | P2 | `test_colour_column_render_value_has_color_branch` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_255_ColourColumn_render.py` | L139→L140 (Đúng) | Pass |
