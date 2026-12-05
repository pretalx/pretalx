# U173 · `UserEventPreferences._retrieve_parent` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/preferences.py` (dòng 46–71)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U173_UserEventPreferences__retrieve_parent.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U173-BB-06 | Biên | độ sâu path (số khóa): P1 (biên 1 khóa) | preferences={'a':1} | _retrieve_parent('a') | Trả (preferences, 'a') | Đúng như kết quả mong đợi | Pass |
| U173-BB-07 | Cận biên | độ sâu path (số khóa): P2 (cận biên 2 khóa) | preferences={} | _retrieve_parent('x.y') | Trả (None, 'y'); preferences không đổi | Đúng như kết quả mong đợi | Pass |
