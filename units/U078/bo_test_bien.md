# U078 · `resolve_envelope` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 102–127)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U078_resolve_envelope.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U078-BB-07 | Biên | reply_to 0 địa chỉ; event P1 | - | resolve_envelope(None, None) | reply_to == [] | Đúng như kết quả mong đợi | Pass |
| U078-BB-08 | Cận biên | reply_to str 2 địa chỉ có phần rỗng | - | resolve_envelope(E, 'a@x.org,,b@y.org') | reply_to==['a@x.org','b@y.org'] | Đúng như kết quả mong đợi | Pass |
