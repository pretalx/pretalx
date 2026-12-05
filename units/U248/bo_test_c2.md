# U248 · `get_field_label` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 839–847)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U248_get_field_label.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U248-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L840→L841 (Đúng); L840→L842 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U248-WB-01 | P1 | Kịch bản dựng trong test: branches | assert get_field_label("title", model) == "Talk Title"; assert get_field_label("duration", model) == "Duration Verbose"; assert get_field_label("custom_field_name", model) == "Custom Field Name" | L840→L841 (Đúng); L840→L842 (Sai) | Pass |
