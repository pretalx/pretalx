# V2-032 · `PretalxTable.configure` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 530–578)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_032_PretalxTable_configure.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-032-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 12 → 6 → 7 → 6 → 10 → 8 → 9 → 8 → 11 → 12 → 13 → 12 → 14 → 15 → 16 → 15 → 17 → EXIT` | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-032-WB-01 | P1 | `test_pretalx_table_configure_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_032_PretalxTable_configure.py` | L536→L537 (Đúng); L536→L542 (Sai); L546→L547 (Đúng); L546→L564 (Sai); L550→L551 (Đúng); L550→L559 (Sai); L552→L553 (Đúng); L552→L561 (Sai); L564→L565 (Đúng); L564→L566 (Sai); L570→L574 (Đúng); L570→L578 (Sai) | Pass |
