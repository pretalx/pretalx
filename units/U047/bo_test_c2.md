# U047 · `ActionsColumn.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 376–418)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U047_ActionsColumn_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 18`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U047-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 11 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 4 → 9 → 10 → 11 → 12 → EXIT` | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) |
| P2 | U047-WB-02 | `START → 1 → 2 → EXIT` | L377→L378 (Đúng) |
| P3 | U047-WB-03 | `START → 1 → 3 → 4 → 11 → 13 → EXIT` | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U047-WB-01 | P1 | Kịch bản dựng trong test: actions column render buttons menu and divider | assert '<a href="/edit/5" class="btn btn-sm btn-primary">Edit</a>' in html; assert "[menu:[item:Info]<hr>[item:Delete]]" in html; assert len(captured) == 3 | L377→L380 (Sai); L386→L387 (lặp); L386→L399 (thoát vòng lặp); L389→L390 (Đúng); L389→L394 (Sai); L394→L395 (Đúng); L394→L396 (Sai); L396→L386 (Sai); L396→L397 (Đúng); L400→L401 (Đúng) | Pass |
| U047-WB-02 | P2 | Kịch bản dựng trong test: actions column render empty and no pk | assert empty_col.render(SimpleNamespace(pk=1), SimpleNamespace()) == ""; assert col.render(SimpleNamespace(pk=None), SimpleNamespace()) == "" | L377→L378 (Đúng) | Pass |
| U047-WB-03 | P3 | Kịch bản dựng trong test: actions column render without menu items | assert html == '<div class="action-column"></div>' | L377→L380 (Sai); L386→L399 (thoát vòng lặp); L400→L417 (Sai) | Pass |
