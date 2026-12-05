# U209 · `PretalxTable._is_model_field` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/table.py` (dòng 503–512)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U209_PretalxTable__is_model_field.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U209-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L505→L506 (Đúng); L505→L507 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U209-WB-01 | P1 | Kịch bản dựng trong test: pretalx table is model field branches | assert table._is_model_field("title") is False; assert table._is_model_field("title") is True; assert table._is_model_field("unknown") is False | L505→L506 (Đúng); L505→L507 (Sai) | Pass |
