# U385 · `User.get_initials` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 204–205)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U385_User_get_initials.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U385-BB-03 | Biên | số từ trong display name: P1 (biên 1 từ) | user.name='alice' | get_initials() | 'A' | Đúng như kết quả mong đợi | Pass |
| U385-BB-04 | Cận biên | số từ trong display name: P2 (cận biên 2 từ) | user.name='alice bob' | get_initials() | 'AB' | Đúng như kết quả mong đợi | Pass |
| U385-BB-05 | Cận biên | số từ trong display name: P3 (cận biên 3 từ) | user.name='alice bob carol' | get_initials() | 'AB' | Đúng như kết quả mong đợi | Pass |
