# U283 · `can_change_any_organiser_settings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/rules.py` (dòng 67–70)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U283_can_change_any_organiser_settings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U283-WB-01 | `START → 1 → EXIT` | user.is_administrator = Sai; for team in user.cached_teams = lặp; for team in user.cached_teams = thoát |
| P2 | U283-WB-02 | `START → 1 → EXIT` | user.is_administrator = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U283-WB-01 | P1 | is_admin=False; teams=[namespace(can_change_organiser_settings=False)] | expected=False ¦ assert can_change_any_organiser_settings(user, None) is expected | user.is_administrator = Sai; for team in user.cached_teams = lặp; for team in user.cached_teams = thoát | Pass |
| U283-WB-02 | P2 | is_admin=True; teams=[] | expected=True ¦ assert can_change_any_organiser_settings(user, None) is expected | user.is_administrator = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
