# U208 · `PretalxTable._reflect_data_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 277–288)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U208_PretalxTable__reflect_data_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U208-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L281→L282 (Đúng); L281→L283 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U208-WB-01 | P1 | order_by=['unknown', 'pk'] | expected=None ¦ assert not table.order_by; assert tuple(table.order_by) == expected | L281→L282 (Đúng); L281→L283 (Sai) | Pass |
