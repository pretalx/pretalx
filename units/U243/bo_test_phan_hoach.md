# U243 · `mail_backend_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 39–57)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U243_mail_backend_for_event.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| mail_settings['smtp_use_custom'] | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| force_custom | P1: False; P2: True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U243-BB-01 | mail_settings['smtp_use_custom']: P2; force_custom: P1 | event.mail_settings smtp_use_custom=False | mail_backend_for_event(E) | Trả mailers.default | Đúng như kết quả mong đợi | Pass |
| U243-BB-02 | mail_settings['smtp_use_custom']: P1; force_custom: P1 | smtp_use_custom=True, host='smtp.x.org', port=587, username='u', password='p', use_tls=True, use_ssl=False | mail_backend_for_event(E) | CustomSMTPBackend với timeout=600, host='smtp.x.org', port=587, username='u', password='p', use_tls=True, use_ssl=False | Đúng như kết quả mong đợi | Pass |
| U243-BB-03 | mail_settings['smtp_use_custom']: P2; force_custom: P2 | smtp_use_custom=False, cấu hình SMTP như trên | mail_backend_for_event(E, force_custom=True) | CustomSMTPBackend với timeout=10 | Đúng như kết quả mong đợi | Pass |
