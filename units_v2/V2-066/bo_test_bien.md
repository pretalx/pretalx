# U080 · `User.get_permissions_for_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U080_User_get_permissions_for_event.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U080-BB-05 | Biên | event_permission_cache[event.pk]: P2; is_administrator: P2 (biên số team=0) | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | Pass |
| U080-BB-06 | Cận biên | team liên quan: P1; team.is_reviewer & limit_track_pks: P1 (cận biên số team=1) | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks set() | Đúng như kết quả mong đợi | Pass |
| U080-BB-07 | Cận biên | team.is_reviewer & limit_track_pks: P2 (cận biên số team=2) | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks=={'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | Pass |
