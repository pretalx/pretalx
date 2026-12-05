# U212 · `user_teams_in_organiser` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/queries/team.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U212_user_teams_in_organiser.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U212-BB-06 | Biên | cached_teams: 0 | user không thuộc team nào | organiser=O | [] (list rỗng) | Đúng như kết quả mong đợi | Pass |
| U212-BB-07 | Cận biên | cached_teams: 1 | user có đúng 1 team T1 thuộc O | organiser=O | [T1] | Đúng như kết quả mong đợi | Pass |
