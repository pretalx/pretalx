# U188 · `validate_attendee_signup_settings` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/event.py` (dòng 26–39)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U188_validate_attendee_signup_settings.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U188-BB-07 | Biên | domains: P1 / 0 phần tử | - | value={'signup_domains': []} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U188-BB-08 | Biên | domains: 1 phần tử hợp lệ | - | value={'signup_domains':['example.org']} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U188-BB-09 | Cận biên | domains: 2 phần tử, phần tử 2 sai | - | value={'signup_domains':['example.org','not a domain']} | ValidationError từ validate_domain_name ('Enter a valid domain name.') | Đúng như kết quả mong đợi | Pass |
