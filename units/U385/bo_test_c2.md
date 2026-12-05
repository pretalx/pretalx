# U385 · `User.get_initials` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 204–205)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U385_User_get_initials.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U385-WB-01 | `START → 1 → EXIT` | for part in self.get_display_name().split()[:2] = lặp; for part in self.get_display_name().split()[:2] = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U385-WB-01 | P1 | name='Ada Byron Lovelace' | expected='AB' ¦ assert user.get_initials() == expected | for part in self.get_display_name().split()[:2] = lặp; for part in self.get_display_name().split()[:2] = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
