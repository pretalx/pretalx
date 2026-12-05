# U212 · `user_teams_in_organiser` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/domain/queries/team.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U212_user_teams_in_organiser.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U212-WB-01 | `START → 1 → EXIT` | for team in user.cached_teams = lặp; for team in user.cached_teams = thoát; team.organiser_id == organiser.pk = Sai; team.organiser_id == organiser.pk = Đúng; all(getattr(team, field) == value for field, valu… = Sai; all(getattr(team, field) == value for field, valu… = Đúng; for field, value in filters.items() = lặp; for field, value in filters.items() = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U212-WB-01 | P1 | Kịch bản dựng trong test: filters by organiser and extra fields | assert user_teams_in_organiser(user, organiser, can_change_teams=True) == [matching]; assert user_teams_in_organiser(user, organiser) == [matching, wrong_flag] | for team in user.cached_teams = lặp; for team in user.cached_teams = thoát; team.organiser_id == organiser.pk = Sai; team.organiser_id == organiser.pk = Đúng; all(getattr(team, field) == value for field, valu… = Sai; all(getattr(team, field) == value for field, valu… = Đúng; for field, value in filters.items() = lặp; for field, value in filters.items() = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`8/8`).
