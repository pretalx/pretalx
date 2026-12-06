# V2-034 · `MailSettingsForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_034_MailSettingsForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-034-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) |
| P2 | V2-034-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 12 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) |
| P3 | V2-034-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L98 (Đúng); L100→L102 (Đúng) |
| P4 | V2-034-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → 13 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-034-WB-01 | P1 | `test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[localhost-False-False]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_034_MailSettingsForm_clean.py` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-02 | P2 | `test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_034_MailSettingsForm_clean.py` | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) | Pass |
| V2-034-WB-03 | P3 | `test_mail_settings_form_clean_restores_empty_password_when_username_present` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_034_MailSettingsForm_clean.py` | L95→L98 (Đúng); L100→L102 (Đúng) | Pass |
| V2-034-WB-04 | P4 | `test_mail_settings_form_clean_requires_encryption_for_non_localhost` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_034_MailSettingsForm_clean.py` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) | Pass |
