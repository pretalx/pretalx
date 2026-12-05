# U090 · `PretalxTable.order_by` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 306–335)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U090_PretalxTable_order_by.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U090-WB-01 | `START → 1 → 2 → 1 → 13 → 3 → 4 → 3 → 6 → 4 → 3 → 4 → 5 → 6 → 7 → 6 → 12 → 8 → 9 → 8 → 11 → 9 → 8 → 9 → 10 → EXIT` | L314→L316 (Đúng); L314→L335 (Sai); L319→L320 (lặp); L319→L324 (thoát vòng lặp); L321→L319 (Sai); L321→L322 (Đúng); L324→L325 (Đúng); L324→L332 (Sai); L326→L327 (lặp); L326→L331 (thoát vòng lặp); L328→L326 (Sai); L328→L329 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U090-WB-01 | P1 | Kịch bản dựng trong test: pretalx table order by setter branches | assert tuple(table.order_by) == ("title",); assert tuple(table.order_by) == (); assert tuple(table.order_by) == ("title", "state"); … (+2 assert) | L314→L316 (Đúng); L314→L335 (Sai); L319→L320 (lặp); L319→L324 (thoát vòng lặp); L321→L319 (Sai); L321→L322 (Đúng); L324→L325 (Đúng); L324→L332 (Sai); L326→L327 (lặp); L326→L331 (thoát vòng lặp); L328→L326 (Sai); L328→L329 (Đúng) | Pass |
