# U332 · `ColourColumn.value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 145–148)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U332_ColourColumn_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U332-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L146→L147 (Đúng); L146→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U332-WB-01 | P1 | Kịch bản dựng trong test: colour column value with and without color attr | assert col.value(_Colored()) == "Red"; assert col.value("plain") == "plain" | L146→L147 (Đúng); L146→L148 (Sai) | Pass |
