# V2-066 · `User.get_permissions_for_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_066_User_get_permissions_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-066-WB-01 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 7 → 14 → 9 → 10 → 9 → 11 → 12 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) |
| P2 | V2-066-WB-02 | `START → 1 → 3 → 4 → 5 → 7 → 14 → EXIT` | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) |
| P3 | V2-066-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 7 → 14 → 9 → 10 → 9 → 11 → 13 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) |
| P4 | V2-066-WB-04 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-066-WB-01 | P1 | `test_get_permissions_for_event_blanket_reviewer_team_short_circuits_track_pks` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_066_User_get_permissions_for_event.py` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) | Pass |
| V2-066-WB-02 | P2 | `test_get_permissions_for_event_administrator_with_no_teams` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_066_User_get_permissions_for_event.py` | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) | Pass |
| V2-066-WB-03 | P3 | `test_get_permissions_for_event_combines_matching_teams_and_track_restrictions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_066_User_get_permissions_for_event.py` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) | Pass |
| V2-066-WB-04 | P4 | `test_get_permissions_for_event_returns_cached_permissions` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_066_User_get_permissions_for_event.py` | L337→L338 (Đúng) | Pass |
