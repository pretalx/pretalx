# U354 · `deliver_payload` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U354_deliver_payload.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U354-WB-01 | `START → 1 → 3 → EXIT` | L224→L226 (Sai) |
| P2 | U354-WB-02 | `START → 1 → 2 → EXIT` | L224→L225 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U354-WB-01 | P1 | Kịch bản dựng trong test: builds and sends message | assert sent == [ { "to": ["user@example.org"], "subject": "Hi", "body": "Body", "html": "<p>Body</p>", "reply_to": ["r@x.org"], "sender": "Sender <s@x.org>", "cc": ["cc@x.org"], "bcc": ["bcc@x.org"], "attachments": [], } ] | L224→L226 (Sai) | Pass |
| U354-WB-02 | P2 | Kịch bản dựng trong test: noops when filtered empty | assert result is None; assert called == [] | L224→L225 (Đúng) | Pass |
