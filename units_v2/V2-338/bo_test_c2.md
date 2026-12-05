# U374 · `TableExportView.table_picker_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 91–94)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U374_TableExportView_table_picker_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U374-WB-01 | `START → 1 → 3 → EXIT` | L92→L94 (Sai) |
| P2 | U374-WB-02 | `START → 1 → 2 → EXIT` | L92→L93 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U374-WB-01 | P1 | Kịch bản dựng trong test: table export view table picker form returns form when no table | assert view.table_picker_form == "picker-form"; assert captured["choices"] == [("TableA", "Table A")] | L92→L94 (Sai) | Pass |
| U374-WB-02 | P2 | Kịch bản dựng trong test: table export view table picker form returns none when table selected | assert view.table_picker_form is None | L92→L93 (Đúng) | Pass |
