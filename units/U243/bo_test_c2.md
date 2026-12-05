# U243 · `mail_backend_for_event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 39–57)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U243_mail_backend_for_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U243-WB-01 | `START → 1 → 2 → EXIT` | L46→L47 (Đúng) |
| P2 | U243-WB-02 | `START → 1 → 3 → EXIT` | L46→L57 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U243-WB-01 | P1 | smtp_use_custom=False; force_custom=True | expected_timeout=10 ¦ assert result == "custom-backend"; assert captured["timeout"] == expected_timeout; assert captured["host"] == "smtp.custom.org" | L46→L47 (Đúng) | Pass |
| U243-WB-02 | P2 | Kịch bản dựng trong test: returns default mailer | assert mail_backend_for_event(event) == "default-backend" | L46→L57 (Sai) | Pass |
