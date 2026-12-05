# U207 · `filters_to_querydict` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 366–373)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U207_filters_to_querydict.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U207-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → EXIT` | L368→L369 (lặp); L368→L373 (thoát vòng lặp); L369→L370 (Đúng); L369→L372 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U207-WB-01 | P1 | Dựng trong test_filters_to_querydict() | assert dict(empty) == {}; assert qd.getlist("state") == ["accepted", "confirmed"]; assert qd["q"] == "123" | L368→L369 (lặp); L368→L373 (thoát vòng lặp); L369→L370 (Đúng); L369→L372 (Sai) | Pass |
