# V2-290 · `remove_team_member` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/team.py` (dòng 98–114)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_290_remove_team_member.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-290-BB-03 | Biên | số token khớp = 0 | `member.api_tokens.active().filter(...)` trả về `[]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` không được gọi (0 lần); trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-290-BB-04 | Cận biên | số token khớp = 1 | `member.api_tokens.active().filter(...)` trả về `[token1]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` được gọi đúng 1 lần với `token1`; trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-290-BB-05 | Cận biên | số token khớp = 2 | `member.api_tokens.active().filter(...)` trả về `[token1, token2]` | `remove_team_member(team=team, member=member, actor=actor)` | `update_token_events` được gọi 2 lần với `token1`, `token2`; trả về `None` | Đúng như kết quả mong đợi | Pass |
