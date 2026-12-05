# U249 · `MailDetail.form_valid` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 329–348)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U249_MailDetail_form_valid.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U249-BB-05 | Biên | lỗi: 1 | get_send_mail_exceptions trả ['SMTP not configured'] | POST form='send' | M đã lưu nhưng không gửi; 1 messages.error 'SMTP not configured'; redirect get_success_url() | Đúng như kết quả mong đợi | Pass |
| U249-BB-06 | Cận biên | lỗi: 2 | trả ['e1','e2'] | POST form='send' | 2 messages.error 'e1','e2'; send_draft không gọi; redirect | Đúng như kết quả mong đợi | Pass |
