# U232 · `drop_sensitive_keys` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 29–36)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U232_drop_sensitive_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U232-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L30→L31 (Đúng); L30→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U232-WB-01 | P1 | Kịch bản dựng trong test: recursively strips sensitive dict keys | assert drop_sensitive_keys(payload) == { "name": "Alice", "nested": {"role": "speaker"}, "tags": ["a", "b"], } | L30→L31 (Đúng); L30→L36 (Sai) | Pass |
