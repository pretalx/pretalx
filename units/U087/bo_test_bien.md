# U087 · `check_system_email` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/checks.py` (dòng 119–158)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U087_check_system_email.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U087-BB-09 | Biên | mail.port: min=0 (P2) | OPTIONS host='smtp.example.org', port=0, MAIL_FROM hợp lệ | app_configs=None | Trả về [W003 msg='Missing email configuration: mail.port'] | Đúng như kết quả mong đợi | Pass |
| U087-BB-10 | Cận biên | mail.port: min+1=1 (P1) | port=1, các trường khác hợp lệ | app_configs=None | Trả về [] | Đúng như kết quả mong đợi | Pass |
| U087-BB-11 | Cận biên | mail.port: min-1=-1 / max+1=65536 | port=-1 (lần 1), port=65536 (lần 2), các trường khác hợp lệ | app_configs=None | Mong đợi cảnh báo cổng không hợp lệ; thực tế mã trả [] vì chỉ kiểm tra falsy [NGHI LỖI: không kiểm tra miền cổng 1..65535] | XFAIL (NGHI LỖI: không kiểm tra miền cổng 1..65535) | XFAIL |
