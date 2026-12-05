# U093 · `PretalxTable.configure` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 530–578)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U093_PretalxTable_configure.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U093-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 10 → 5 → 6 → 5 → 8 → 6 → 7 → 6 → 9 → 10 → 11 → 10 → 12 → 13 → 12 → 14 → EXIT` | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U093-WB-01 | P1 | Kịch bản dựng trong test: pretalx table configure branches | assert table.configure(req1) is None; assert table.columns["title"].visible is True; assert table.columns["state"].visible is True; … (+12 assert) | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) | Pass |
