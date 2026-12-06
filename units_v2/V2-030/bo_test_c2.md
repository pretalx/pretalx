# V2-030 · `ActionsColumn.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 376–418)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_030_ActionsColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 18`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-030-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 12 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → 4 → 10 → 11 → 13 → 14 → EXIT` | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) |
| P2 | V2-030-WB-02 | `START → 1 → 2 → EXIT` | L377→L378 (Đúng) |
| P3 | V2-030-WB-03 | `START → 1 → 3 → 4 → 12 → 13 → 15 → EXIT` | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-030-WB-01 | P1 | `test_actions_column_render_buttons_menu_and_divider` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_030_ActionsColumn_render.py` | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) | Pass |
| V2-030-WB-02 | P2 | `test_actions_column_render_empty_and_no_pk` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_030_ActionsColumn_render.py` | L377→L378 (Đúng) | Pass |
| V2-030-WB-03 | P3 | `test_actions_column_render_without_menu_items` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_030_ActionsColumn_render.py` | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) | Pass |
