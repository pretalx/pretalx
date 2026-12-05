# U092 · `PretalxTable._merge_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 518–528)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U092_PretalxTable__merge_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U092-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L524→L525 (Đúng); L524→L526 (Sai); L526→L527 (Đúng); L526→L528 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U092-WB-01 | P1 | Kịch bản dựng trong test: pretalx table merge ordering branches | assert table._merge_ordering([], ["title"]) == []; assert table._merge_ordering(["title"], []) == ["title"]; assert table._merge_ordering(["title", "state"], ["code", "pk"]) == ["title", "state"]; … (+2 assert) | L524→L525 (Đúng); L524→L526 (Sai); L526→L527 (Đúng); L526→L528 (Sai) | Pass |
