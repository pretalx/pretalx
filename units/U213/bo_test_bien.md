# U213 · `can_view_speaker_names` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/rules.py` (dòng 8–18)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U213_can_view_speaker_names.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U213-BB-04 | Biên | số team: 0 | user không thuộc team reviewer; phase cho phép (can_see_speaker_names=True) | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U213-BB-05 | Cận biên | số team: 1 không force_hide | user ở 1 team force_hide=False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | Pass |
| U213-BB-06 | Cận biên | số team: 2, 1 không force_hide | team A force_hide=True, team B False; phase cho phép | can_view_speaker_names(user, submission) | True | Đúng như kết quả mong đợi | Pass |
