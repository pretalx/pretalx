# U054 · `UserSettings.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/person.py` (dòng 81–128)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U054_UserSettings_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 27`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U054-WB-01 | `START → 1 → 3 → 6 → 8 → 10 → 13 → 14 → 17 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L128 (Sai) |
| P2 | U054-WB-02 | `START → 1 → 3 → 4 → 17 → EXIT` | L82→L85 (Sai); L85→L86 (Đúng); L88→L128 (Sai) |
| P3 | U054-WB-03 | `START → 1 → 3 → 6 → 8 → 10 → 11 → 17 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L128 (Sai) |
| P4 | U054-WB-04 | `START → 1 → 2 → EXIT` | L82→L83 (Đúng) |
| P5 | U054-WB-05 | `START → 1 → 3 → 6 → 8 → 10 → 13 → 16 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L126 (Sai) |
| P6 | U054-WB-06 | `START → 1 → 3 → 4 → 5 → EXIT` | L82→L85 (Sai); L85→L86 (Đúng); L88→L89 (Đúng) |
| P7 | U054-WB-07 | `START → 1 → 3 → 6 → 7 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L95 (Đúng) |
| P8 | U054-WB-08 | `START → 1 → 3 → 6 → 8 → 9 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L103 (Đúng) |
| P9 | U054-WB-09 | `START → 1 → 3 → 6 → 8 → 10 → 13 → 14 → 15 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L123 (Đúng) |
| P10 | U054-WB-10 | `START → 1 → 3 → 6 → 8 → 10 → 11 → 12 → EXIT` | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U054-WB-01 | P1 | found=False | assert response.status_code == 302; assert recorded["revoke"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L128 (Sai) | Pass |
| U054-WB-02 | P2 | email_change_requested=False | assert response.status_code == 302; assert saved == [True]; assert len(recorded["success"]) == 1; … (+1 assert) | L82→L85 (Sai); L85→L86 (Đúng); L88→L128 (Sai) | Pass |
| U054-WB-03 | P3 | found=False | assert response.status_code == 302; assert recorded["upgrade"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L128 (Sai) | Pass |
| U054-WB-04 | P4 | Kịch bản dựng trong test: user settings post cancel email change | assert response.status_code == 302; assert recorded["cancel"] == [view.request.user]; assert len(recorded["success"]) == 1 | L82→L83 (Đúng) | Pass |
| U054-WB-05 | P5 | Kịch bản dựng trong test: user settings post invalid falls back to get | assert result == "get-response"; assert len(recorded["error"]) == 1 | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L126 (Sai) | Pass |
| U054-WB-06 | P6 | email_change_requested=True | assert response.status_code == 302; assert saved == [True]; assert len(recorded["success"]) == 1; … (+1 assert) | L82→L85 (Sai); L85→L86 (Đúng); L88→L89 (Đúng) | Pass |
| U054-WB-07 | P7 | Kịch bản dựng trong test: user settings post profile form | assert response.status_code == 302; assert saved == [True]; assert recorded["log_action"] == ["pretalx.user.profile.update"] | L82→L85 (Sai); L85→L94 (Sai); L94→L95 (Đúng) | Pass |
| U054-WB-08 | P8 | Kịch bản dựng trong test: user settings post token form | assert response.status_code == 302; assert len(recorded["info"]) == 1; assert "secret-tok" in recorded["info"][0]; … (+1 assert) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L103 (Đúng) | Pass |
| U054-WB-09 | P9 | found=True | assert response.status_code == 302; assert recorded["revoke"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L119 (Sai); L119→L120 (Đúng); L122→L123 (Đúng) | Pass |
| U054-WB-10 | P10 | found=True | assert response.status_code == 302; assert recorded["upgrade"] == ([token] if found else []); assert len(recorded["success"]) == (1 if found else 0) | L82→L85 (Sai); L85→L94 (Sai); L94→L98 (Sai); L98→L114 (Sai); L114→L115 (Đúng); L116→L117 (Đúng) | Pass |
