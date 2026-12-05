# U381 · `UserForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 281–303)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U381_UserForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U381-WB-01 | `START → 1 → 2 → EXIT` | L302→L303 (Đúng) |
| P2 | U381-WB-02 | `START → 1 → EXIT` | L302→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U381-WB-01 | P1 | orga=False | assert form.request is request; assert form.is_registration is False; assert form.hide_login is True; … (+5 assert) | L302→L303 (Đúng) | Pass |
| U381-WB-02 | P2 | orga=True | assert form.request is request; assert form.is_registration is False; assert form.hide_login is True; … (+5 assert) | L302→thoát hàm (Sai) | Pass |
