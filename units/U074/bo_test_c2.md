# U074 · `XLSXSerializer.format_value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 226–247)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U074_XLSXSerializer_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U074-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → EXIT` | L227→L228 (Đúng); L227→L238 (Sai); L238→L239 (Đúng); L238→L240 (Sai); L240→L242 (Đúng); L240→L243 (Sai); L243→L246 (Đúng); L243→L247 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U074-WB-01 | P1 | Kịch bản dựng trong test: xlsx serializer format value branches | assert ser.format_value([True, False, None, "x"]) == "Yes, No, , x"; assert ser.format_value(aware_dt) == timezone.localtime(aware_dt); assert ser.format_value(old_date) == "1899-12-31"; … (+6 assert) | L227→L228 (Đúng); L227→L238 (Sai); L238→L239 (Đúng); L238→L240 (Sai); L240→L242 (Đúng); L240→L243 (Sai); L243→L246 (Đúng); L243→L247 (Sai) | Pass |
