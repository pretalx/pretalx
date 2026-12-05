# U252 · `is_deletable_speaker_profile` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/rules.py` (dòng 45–55)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U252_is_deletable_speaker_profile.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U252-BB-05 | Biên | submission_count (annotate): P1 (biên count=0) | profile managed, annotate submission_count=0 | is_deletable_speaker_profile(user, profile) | True | Đúng như kết quả mong đợi | Pass |
| U252-BB-06 | Cận biên | submission_count (annotate): P2 (cận biên count=1) | profile managed, annotate submission_count=1 | is_deletable_speaker_profile(user, profile) | False | Đúng như kết quả mong đợi | Pass |
