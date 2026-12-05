# U162 · `OrgaTableMixin.get_table_pagination` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 712–728)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U162_OrgaTableMixin_get_table_pagination.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U162-WB-01 | `START → 1 → 3 → 5 → 6 → EXIT` | L714→L716 (Sai); L716→L718 (Sai); L719→L724 (Đúng) |
| P2 | U162-WB-02 | `START → 1 → 2 → EXIT` | L714→L715 (Đúng) |
| P3 | U162-WB-03 | `START → 1 → 3 → 4 → EXIT` | L714→L716 (Sai); L716→L717 (Đúng) |
| P4 | U162-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L714→L716 (Sai); L716→L718 (Sai); L719→L728 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U162-WB-01 | P1 | Kịch bản dựng trong test: orga table mixin get table pagination persists page size for authenticated user | assert result == {"per_page": 25}; assert saved_prefs == [("tables.talks.page_size", 25, True)] | L714→L716 (Sai); L716→L718 (Sai); L719→L724 (Đúng) | Pass |
| U162-WB-02 | P2 | Kịch bản dựng trong test: orga table mixin get table pagination false for dragsort | assert view.get_table_pagination(table) is False | L714→L715 (Đúng) | Pass |
| U162-WB-03 | P3 | Kịch bản dựng trong test: orga table mixin get table pagination false for print | assert view.get_table_pagination(table) is False | L714→L716 (Sai); L716→L717 (Đúng) | Pass |
| U162-WB-04 | P4 | Kịch bản dựng trong test: orga table mixin get table pagination skips preference when unauthenticated | assert view.get_table_pagination(table) == {"per_page": 25} | L714→L716 (Sai); L716→L718 (Sai); L719→L728 (Sai) | Pass |
