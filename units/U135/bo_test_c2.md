# U135 · `CSVSerializer.format_value` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 136–148)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U135_CSVSerializer_format_value.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U135-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → EXIT` | L137→L138 (Đúng); L137→L139 (Sai); L139→L140 (Đúng); L139→L141 (Sai); L141→L142 (Đúng); L141→L144 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L147 (Đúng); L146→L148 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U135-WB-01 | P1 | Kịch bản dựng trong test: csv serializer format value branches | assert ser.format_value(None) == ""; assert ser.format_value(True) == "Yes"; assert ser.format_value(False) == "No"; … (+6 assert) | L137→L138 (Đúng); L137→L139 (Sai); L139→L140 (Đúng); L139→L141 (Sai); L141→L142 (Đúng); L141→L144 (Sai); L144→L145 (Đúng); L144→L146 (Sai); L146→L147 (Đúng); L146→L148 (Sai) | Pass |
