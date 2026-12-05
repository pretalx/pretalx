# U234 · `PretalxTable.current_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 362–371)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U234_PretalxTable_current_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U234-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 6 → 5 → 7 → EXIT` | L363→L364 (Đúng); L363→L365 (Sai); L366→L367 (lặp); L366→L371 (thoát vòng lặp); L367→L368 (Đúng); L367→L370 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U234-WB-01 | P1 | Kịch bản dựng trong test: pretalx table current ordering | assert table.current_ordering == []; assert table.current_ordering == [ {"column": "title", "direction": "asc"}, {"column": "state", "direction": "desc"}, ] | L363→L364 (Đúng); L363→L365 (Sai); L366→L367 (lặp); L366→L371 (thoát vòng lặp); L367→L368 (Đúng); L367→L370 (Sai) | Pass |
