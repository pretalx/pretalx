# U080 · `User.get_permissions_for_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U080_User_get_permissions_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U080-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 12 → 7 → 8 → 7 → 9 → 10 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) |
| P2 | U080-WB-02 | `START → 1 → 3 → 4 → 6 → 12 → EXIT` | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) |
| P3 | U080-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 6 → 12 → 7 → 8 → 7 → 9 → 11 → EXIT` | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) |
| P4 | U080-WB-04 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U080-WB-01 | P1 | Kịch bản dựng trong test: blanket reviewer team short circuits track pks | assert perms == {"is_reviewer", "can_view_submissions"}; assert user.event_permission_cache[5]["reviewer_team_pks"] == {"__all__"} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L364 (Đúng) | Pass |
| U080-WB-02 | P2 | Kịch bản dựng trong test: administrator with no teams | assert perms == { "can_create_events", "can_change_teams", "can_change_organiser_settings", "can_change_event_settings", "can_change_submissions", }; assert user.event_permission_cache[2] == { "permissions": perms, "reviewer_team_pks": set(), } | L337→L339 (Sai); L340→L341 (Đúng); L357→L367 (thoát vòng lặp) | Pass |
| U080-WB-03 | P3 | Kịch bản dựng trong test: combines matching teams and track restrictions | assert perms == {"can_change_submissions", "is_reviewer"}; assert user.event_permission_cache[5]["reviewer_team_pks"] == {4} | L337→L339 (Sai); L340→L350 (Sai); L357→L358 (lặp); L357→L367 (thoát vòng lặp); L359→L360 (Đúng); L359→L361 (Sai); L361→L366 (Sai) | Pass |
| U080-WB-04 | P4 | Kịch bản dựng trong test: returns cached permissions | assert user.get_permissions_for_event(event) == {"cached_perm"} | L337→L338 (Đúng) | Pass |
