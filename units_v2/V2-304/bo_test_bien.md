# V2-304 · `WriteTeamsMailForm.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 44–61)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_304_WriteTeamsMailForm___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-304-BB-05 | Biên | `len(reviewer_teams) = 0` (với `len(other_teams) = 1`) | `reviewer_teams=[]`, `other_teams=[O1]`, `teams.all()=[O1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices == [(10, "O1")]` (không tách optgroup) | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-06 | Biên | `len(other_teams) = 0` (với `len(reviewer_teams) = 1`) | `reviewer_teams=[R1]`, `other_teams=[]`, `teams.all()=[R1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices == [(1, "R1")]` (không tách optgroup) | Đúng như kết quả mong đợi | Pass |
| V2-304-BB-07 | Cận biên | `len(reviewer_teams) = 1`, `len(other_teams) = 1` (0+1 ở cả hai tập) | `reviewer_teams=[R1]`, `other_teams=[O1]` | `WriteTeamsMailForm.__init__(form)` | `recipients.choices` tách thành 2 optgroup: `Reviewers` có `[(1, "R1")]`, `Other teams` có `[(10, "O1")]` | Đúng như kết quả mong đợi | Pass |
