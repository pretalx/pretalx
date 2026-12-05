# U087 · `check_system_email` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/checks.py` (dòng 119–158)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U087_check_system_email.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| app_configs | P1: None/[] → kiểm tra | P2: list khác rỗng → [] | không có biên số – chỉ phân hoạch |
| MAILERS['default']['OPTIONS'] | P1: None/không có (không xét host/port); P2: dict có host, port | - | không có biên số – chỉ phân hoạch |
| mail.host | P1: chuỗi khác rỗng | P2: '' hoặc None → thiếu | không có biên số – chỉ phân hoạch |
| mail.port | P1: số > 0 | P2: 0/None → thiếu (falsy) | min-1=-1, min=0 (falsy), min+1=1, nom=587, max=65535, max+1=65536 |
| settings.MAIL_FROM | P1: địa chỉ hợp lệ 'a@b.org'; P2: dạng 'Tên <a@b.org>' | P3: '' → thiếu mail.from; P4: chuỗi không chứa '@' → E003 | không có biên số – chỉ phân hoạch |
| use_tls / use_ssl | P1: chỉ 1 trong 2 True hoặc cả 2 False | P2: cả hai True → E002 | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U087-BB-01 | app_configs: P1; MAILERS['default']['OPTIONS']: P2; mail.host: P1; mail.port: P1; settings.MAIL_FROM: P1; use_tls / use_ssl: P1 | MAILERS={'default':{'OPTIONS':{'host':'smtp.example.org','port':587,'use_tls':True,'use_ssl':False}}}, MAIL_FROM='orga@example.org' | app_configs=None | Trả về [] (không lỗi) | Đúng như kết quả mong đợi | Pass |
| U087-BB-02 | app_configs: P1; MAILERS['default']['OPTIONS']: P1; settings.MAIL_FROM: P2 | MAILERS={} (không có OPTIONS), MAIL_FROM='Pretalx <orga@example.org>' | app_configs=None | Trả về [] (host/port không được kiểm tra khi OPTIONS None; parseaddr lấy được địa chỉ có '@') | Đúng như kết quả mong đợi | Pass |
| U087-BB-03 | app_configs: P2 | MAILERS cấu hình bất kỳ (kể cả thiếu host) | app_configs=[<AppConfig>] | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U087-BB-04 | mail.host: P2 | OPTIONS host='', port=587, use_tls=True, use_ssl=False; MAIL_FROM='orga@example.org' | app_configs=None | Trả về [CheckMessage WARNING id='pretalx.W003', msg='Missing email configuration: mail.host', hint kết thúc '#the-mail-section'] | Đúng như kết quả mong đợi | Pass |
| U087-BB-05 | mail.port: P2 | OPTIONS host='smtp.example.org', port=None, use_tls=True, use_ssl=False; MAIL_FROM='orga@example.org' | app_configs=None | Trả về [CheckMessage WARNING id='pretalx.W003', msg='Missing email configuration: mail.port'] | Đúng như kết quả mong đợi | Pass |
| U087-BB-06 | settings.MAIL_FROM: P3 | OPTIONS host='smtp.example.org', port=587, use_tls=True, use_ssl=False; MAIL_FROM='' | app_configs=None | Trả về [CheckMessage WARNING id='pretalx.W003', msg='Missing email configuration: mail.from']; không có E003 (MAIL_FROM rỗng) | Đúng như kết quả mong đợi | Pass |
| U087-BB-07 | settings.MAIL_FROM: P4 | OPTIONS hợp lệ (host, port=587, use_tls=True, use_ssl=False), MAIL_FROM='pretalx' | app_configs=None | Trả về [CheckMessage ERROR id='pretalx.E003', msg='MAIL_FROM is set but does not contain a valid email address.'] | Đúng như kết quả mong đợi | Pass |
| U087-BB-08 | use_tls / use_ssl: P2 | OPTIONS host='smtp.example.org', port=587, use_tls=True, use_ssl=True; MAIL_FROM='orga@example.org' | app_configs=None | Trả về [CheckMessage ERROR id='pretalx.E002', msg='Both mail.tls and mail.ssl are set, but only one of the two may be set.'] | Đúng như kết quả mong đợi | Pass |
