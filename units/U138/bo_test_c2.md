# U138 · `PretalxTable.as_values` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 249–258)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U138_PretalxTable_as_values.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U138-WB-01 | `START → 2 → 3 → 2 → EXIT` | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U138-WB-01 | P1 | Kịch bản dựng trong test: pretalx table export columns and as values | assert export_names == ["title", "state", "static_col"]; assert len(rows) == 3; assert rows[0][0] == "ID"; … (+4 assert) | L253→L254 (lặp); L253→thoát hàm (thoát vòng lặp) | Pass |
