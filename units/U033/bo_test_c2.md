# U033 · `PretalxTable._apply_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 435–501)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U033_PretalxTable__apply_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 34`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U033-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 20 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 18 → 12 → 4 → 12 → 13 → 14 → 13 → 15 → 16 → 15 → 17 → 18 → 4 → 18 → 19 → 20 → 21 → 20 → 22 → EXIT` | L453→L454 (Đúng); L453→L456 (Sai); L457→L458 (lặp); L457→L495 (thoát vòng lặp); L460→L461 (Đúng); L460→L463 (Sai); L467→L471 (Đúng); L467→L476 (Sai); L476→L477 (Đúng); L476→L481 (Sai); L481→L482 (Đúng); L481→L490 (Sai); L482→L457 (thoát vòng lặp); L482→L483 (lặp); L484→L485 (Đúng); L484→L486 (Sai); L486→L487 (Đúng); L486→L489 (Sai); L490→L457 (Sai); L490→L491 (Đúng); L495→L498 (Đúng); L495→L501 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U033-WB-01 | P1 | Kịch bản dựng trong test: pretalx table apply ordering branches | assert table._apply_ordering(qs, []) is qs; assert table._apply_ordering(qs, ["missing", "static_col"]) is qs; assert qs.ordered_by == []; … (+2 assert) | L453→L454 (Đúng); L453→L456 (Sai); L457→L458 (lặp); L457→L495 (thoát vòng lặp); L460→L461 (Đúng); L460→L463 (Sai); L467→L471 (Đúng); L467→L476 (Sai); L476→L477 (Đúng); L476→L481 (Sai); L481→L482 (Đúng); L481→L490 (Sai); L482→L457 (thoát vòng lặp); L482→L483 (lặp); L484→L485 (Đúng); L484→L486 (Sai); L486→L487 (Đúng); L486→L489 (Sai); L490→L457 (Sai); L490→L491 (Đúng); L495→L498 (Đúng); L495→L501 (Sai) | Pass |
