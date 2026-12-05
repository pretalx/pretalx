# V2-397 · `is_speaker` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/rules.py` (dòng 67–71)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_397_is_speaker.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-397-BB-07 | Biên | `len(obj.speakers.all()) = 0` (biên dưới vòng lặp) | `user(pk=1, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[]` | `False` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-08 | Cận biên | `len(obj.speakers.all()) = 1` (`min + 1`, khớp) | `user(pk=1, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[user_id=1]` | `True` | Đúng như kết quả mong đợi | Pass |
| V2-397-BB-09 | Cận biên | `len(obj.speakers.all()) = 2` (`min + 2`, khớp ở phần tử thứ 2) | `user(pk=2, is_anonymous=False)`, `obj._state.adding=False` | `speakers=[user_id=1, user_id=2]` | `True` | Đúng như kết quả mong đợi | Pass |
