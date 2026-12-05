# U079 · `MailSettingsForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 19`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U079-WB-01 | `START → 1 → 3 → 5 → 7 → 9 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) |
| P2 | U079-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) |
| P3 | U079-WB-03 | `START → 1 → 2 → 3 → 4 → EXIT` | L95→L98 (Đúng); L100→L102 (Đúng) |
| P4 | U079-WB-04 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 12 → EXIT` | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U079-WB-01 | P1 | host='localhost'; use_tls=False; use_ssl=False | assert errors == [] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| U079-WB-02 | P2 | Kịch bản dựng trong test: mail settings form clean reports missing host mail from and both tls ssl | assert [field for field, _ in errors] == [ "smtp_host", "mail_from", "smtp_use_tls", ] | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) | Pass |
| U079-WB-03 | P3 | Kịch bản dựng trong test: mail settings form clean restores empty password when username present | assert result["smtp_password"] == "stored" | L95→L98 (Đúng); L100→L102 (Đúng) | Pass |
| U079-WB-04 | P4 | Kịch bản dựng trong test: mail settings form clean requires encryption for non localhost | assert [field for field, _ in errors] == ["smtp_host"] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) | Pass |
