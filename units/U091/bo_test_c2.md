# U091 · `PretalxTable._set_columns` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 385–413)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U091_PretalxTable__set_columns.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U091-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → 9 → 8 → 10 → EXIT` | L395→L396 (lặp); L395→L402 (thoát vòng lặp); L396→L397 (Đúng); L396→L399 (Sai); L407→L408 (Đúng); L407→L410 (Sai); L410→L411 (Đúng); L410→L413 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U091-WB-01 | P1 | Kịch bản dựng trong test: pretalx table set columns branches | assert table.sequence[0] == "pk"; assert table.sequence[-1] == "actions"; assert table.columns["state"].visible is True; … (+5 assert) | L395→L396 (lặp); L395→L402 (thoát vòng lặp); L396→L397 (Đúng); L396→L399 (Sai); L407→L408 (Đúng); L407→L410 (Sai); L410→L411 (Đúng); L410→L413 (Sai) | Pass |
