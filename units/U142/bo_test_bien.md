# U142 · `get_used_placeholders` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 372–384)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U142_get_used_placeholders.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U142-BB-08 | Biên | số placeholder: 0 | - | 'Hello' | set() | Đúng như kết quả mong đợi | Pass |
| U142-BB-09 | Biên | số placeholder: 1 | - | 'Hi {name}' | {'name'} | Đúng như kết quả mong đợi | Pass |
| U142-BB-10 | Cận biên | số placeholder: 2 (+ trùng, + '{}') | - | '{a} {b} {a} {}' | {'a','b'} | Đúng như kết quả mong đợi | Pass |
