# U024 · `check_access_permissions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U024_check_access_permissions.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U024-BB-06 | Biên | events: 0 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); không event | organiser | [] | Đúng như kết quả mong đợi | Pass |
| U024-BB-07 | Biên | can_change_teams: 0 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | Pass |
| U024-BB-08 | Biên | member_count: 0 | team T có đủ quyền nhưng 0 member | organiser | ValidationError (can_change_teams) vì T bị loại | Đúng như kết quả mong đợi | Pass |
| U024-BB-09 | Cận biên | events: 2, event thứ 2 không ai truy cập | T(all_events=False, limit_events=[E1]); E1, E2 | organiser | ValidationError nhắc tên E2 | Đúng như kết quả mong đợi | Pass |
