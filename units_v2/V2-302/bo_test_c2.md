# V2-302 · `deliver_payload` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_302_deliver_payload.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-302-WB-01 | `START → 1 → 2 → EXIT` | L224→L225 (Đúng) |
| P2 | V2-302-WB-02 | `START → 1 → 3 → EXIT` | L224→L226 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-302-WB-01 | P1 | `test_deliver_payload_noops_when_filtered_empty` | settings.DEBUG = False; settings.MAILERS = {'default': {'BACKEND': 'django.core.mail.backends.smtp.EmailBackend'}}; called = [] (+1 thiết lập) | assert result is None; assert called == [] | L224→L225 (Đúng) | Pass |
| V2-302-WB-02 | P2 | `test_deliver_payload_builds_and_sends_message` | settings.DEBUG = True; sent = []; fake_backend = SimpleNamespace(send_messages=lambda msgs: sent.extend(msgs)) (+1 thiết lập) | assert sent == [{'to': ['user@example.org'], 'subject': 'Hi', 'body': 'Body', 'html': '<p>Body</p>', 'reply_t… | L224→L226 (Sai) | Pass |
