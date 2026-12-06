# V2-338 · `TableExportView.table_picker_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 91–94)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_338_TableExportView_table_picker_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-338-WB-01 | `START → 1 → 3 → EXIT` | L92→L94 (Sai) |
| P2 | V2-338-WB-02 | `START → 1 → 2 → EXIT` | L92→L93 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-338-WB-01 | P1 | `test_table_export_view_table_picker_form_returns_form_when_no_table` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_338_TableExportView_table_picker_form.py` | L92→L94 (Sai) | Pass |
| V2-338-WB-02 | P2 | `test_table_export_view_table_picker_form_returns_none_when_table_selected` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_338_TableExportView_table_picker_form.py` | L92→L93 (Đúng) | Pass |
