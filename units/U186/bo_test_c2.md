# U186 · `PretalxTable._validate_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 422–433)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U186_PretalxTable__validate_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U186-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 5 → 6 → EXIT` | L423→L424 (Đúng); L423→L425 (Sai); L428→L429 (lặp); L428→L433 (thoát vòng lặp); L430→L428 (Sai); L430→L431 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U186-WB-01 | P1 | Kịch bản dựng trong test: pretalx table validate ordering branches | assert table._validate_ordering(None) is None; assert table._validate_ordering([]) == []; assert table._validate_ordering(["pk", "actions", "static_col", "missing"]) is None; … (+1 assert) | L423→L424 (Đúng); L423→L425 (Sai); L428→L429 (lặp); L428→L433 (thoát vòng lặp); L430→L428 (Sai); L430→L431 (Đúng) | Pass |
