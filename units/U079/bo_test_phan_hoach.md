# U079 · `MailSettingsForm.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U079_MailSettingsForm_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| smtp_password | P1: == '*'*24 (placeholder) → lấy stored; P2: rỗng + có username → lấy stored; P3: rỗng + không username → giữ rỗng; P4: mật khẩu mới | - | len placeholder: 23, 24, 25 ký tự '*' |
| smtp_use_custom | P1: False → return sớm; P2: True | - | không có biên số – chỉ phân hoạch |
| smtp_host | P1: localhost names; P2: host từ xa | P3: rỗng → lỗi required | không có biên số – chỉ phân hoạch |
| mail_from | P1: có | P2: rỗng → lỗi | không có biên số – chỉ phân hoạch |
| smtp_use_tls/ssl | P1: chỉ TLS; P2: chỉ SSL; P3: không cái nào (chỉ hợp lệ với localhost) | P4: cả hai → lỗi; P5: không cái nào + host từ xa → lỗi | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U079-BB-01 | smtp_password: P1; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='*'*24, smtp_use_tls=True, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | Pass |
| U079-BB-02 | smtp_password: P2; smtp_use_custom: P2; smtp_host: P1; mail_from: P1; smtp_use_tls/ssl: P3 | stored_password='old'; smtp_use_custom=True, smtp_host='localhost', mail_from='a@x.org', smtp_username='u' | smtp_password='', smtp_use_tls=False, smtp_use_ssl=False | cleaned_data['smtp_password']=='old'; không lỗi (localhost được miễn mã hoá) | Đúng như kết quả mong đợi | Pass |
| U079-BB-03 | smtp_password: P3; smtp_use_custom: P1 | stored_password='old'; smtp_use_custom=False, smtp_username='', smtp_host='', mail_from='' | smtp_password='' | cleaned_data['smtp_password']=='' (xoá mật khẩu); không lỗi (return sớm, không validate phần còn lại) | Đúng như kết quả mong đợi | Pass |
| U079-BB-04 | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P2 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=True | cleaned_data['smtp_password']=='newpass'; không lỗi | Đúng như kết quả mong đợi | Pass |
| U079-BB-05 | smtp_password: P4; smtp_use_custom: P2; smtp_host: P3; mail_from: P1; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, mail_from='a@x.org' | smtp_password='newpass', smtp_host='', smtp_use_tls=True | Lỗi field smtp_host code='required' | Đúng như kết quả mong đợi | Pass |
| U079-BB-06 | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P2; smtp_use_tls/ssl: P1 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org' | smtp_password='newpass', mail_from='', smtp_use_tls=True | Lỗi field mail_from 'You have to provide a sender address if you use a custom SMTP server.' | Đúng như kết quả mong đợi | Pass |
| U079-BB-07 | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P4 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=True, smtp_use_ssl=True | Lỗi field smtp_use_tls 'You can activate either SSL or STARTTLS security, but not both at the same time.' | Đúng như kết quả mong đợi | Pass |
| U079-BB-08 | smtp_password: P4; smtp_use_custom: P2; smtp_host: P2; mail_from: P1; smtp_use_tls/ssl: P5 | stored_password='old'; smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org' | smtp_password='newpass', smtp_use_tls=False, smtp_use_ssl=False | Lỗi field smtp_host 'You have to activate either SSL or STARTTLS security if you use a non-local mailserver ...' | Đúng như kết quả mong đợi | Pass |
