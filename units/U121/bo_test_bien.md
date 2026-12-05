# U121 · `filter_recipients` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 79–99)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U121_filter_recipients.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U121-BB-06 | Biên | 0 phần tử hợp lệ (P3) | như trên | to=['', None] | [] | Đúng như kết quả mong đợi | Pass |
| U121-BB-07 | Cận biên | 2 phần tử, 1 debug domain | DEBUG=False, smtp backend | to=['a@pretalx.org','b@example.com'] | ['a@pretalx.org'] | Đúng như kết quả mong đợi | Pass |
