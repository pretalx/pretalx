# U300 · `UserForm._clean_register` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 377–397)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U300_UserForm__clean_register.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U300-WB-01 | `START → 1 → 2 → EXIT` | L378→L379 (Đúng) |
| P2 | U300-WB-02 | `START → 1 → 3 → EXIT` | L378→L383 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U300-WB-01 | P1 | Kịch bản dựng trong test: user form clean register mismatched passwords and duplicate email | assert result == data; assert increments == [True]; assert [field for field, _ in added_errors] == [ "register_password_repeat", "register_email", ] | L378→L379 (Đúng) | Pass |
| U300-WB-02 | P2 | Kịch bản dựng trong test: user form clean register valid passwords and unique email | assert form._clean_register(data) == data; assert added_errors == []; assert increments == [] | L378→L383 (Sai) | Pass |
