# V2-253 · `drop_sensitive_keys` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 29–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_253_drop_sensitive_keys.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-253-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L30→L31 (Đúng); L30→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-253-WB-01 | P1 | `test_drop_sensitive_keys_recursively_strips_sensitive_dict_keys` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_253_drop_sensitive_keys.py` | L30→L31 (Đúng); L30→L36 (Sai) | Pass |
