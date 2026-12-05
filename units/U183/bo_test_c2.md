# U183 · `RequestRequire.validate_tag_count` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 218–225)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U183_RequestRequire_validate_tag_count.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U183-WB-01 | `START → 1 → 2 → 1 → EXIT` | L220→L221 (Đúng); L220→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U183-WB-01 | P1 | Kịch bản dựng trong test: request require validate tag count accepts and rejects | ném forms.ValidationError | L220→L221 (Đúng); L220→thoát hàm (Sai) | Pass |
