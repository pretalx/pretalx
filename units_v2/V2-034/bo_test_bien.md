# U079 · `MailSettingsForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U079_MailSettingsForm_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U079-BB-09 | Biên | password: 24 '*' (P1) | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*24 | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | Pass |
| U079-BB-10 | Cận biên | password: 23 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*23 | cleaned_data['smtp_password']=='*'*23 (coi là mật khẩu mới) | Đúng như kết quả mong đợi | Pass |
| U079-BB-11 | Cận biên | password: 25 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*25 | cleaned_data['smtp_password']=='*'*25 | Đúng như kết quả mong đợi | Pass |
