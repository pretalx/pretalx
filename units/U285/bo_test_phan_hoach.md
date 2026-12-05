# U285 · `MailSettingsForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 86–90)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U285_MailSettingsForm___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| fields['smtp_password'].initial | P1: None/'' ; P2: mật khẩu đã lưu | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U285-BB-01 | fields['smtp_password'].initial: P1 | mail_settings smtp_password='' | MailSettingsForm(obj=E,...) | form.stored_password==''; fields['smtp_password'].initial vẫn ''/None | Đúng như kết quả mong đợi | Pass |
| U285-BB-02 | fields['smtp_password'].initial: P2 | mail_settings smtp_password='secret' | MailSettingsForm(...) | form.stored_password=='secret'; fields['smtp_password'].initial=='*'*24 | Đúng như kết quả mong đợi | Pass |
