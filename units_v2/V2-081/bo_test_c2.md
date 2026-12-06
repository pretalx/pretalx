# V2-081 · `resolve_envelope` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 102–127)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_081_resolve_envelope.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-081-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → 9 → 10 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) |
| P2 | V2-081-WB-02 | `START → 1 → 3 → 4 → 6 → 7 → 8 → 9 → 10 → EXIT` | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) |
| P3 | V2-081-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 9 → 11 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) |
| P4 | V2-081-WB-04 | `START → 1 → 2 → EXIT` | L112→L113 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-081-WB-01 | P1 | `test_resolve_envelope_with_custom_smtp_empty_mail_from_and_event_reply_to` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_081_resolve_envelope.py` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| V2-081-WB-02 | P2 | `test_resolve_envelope_with_event_falls_back_to_event_email_and_formats_str` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_081_resolve_envelope.py` | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) | Pass |
| V2-081-WB-03 | P3 | `test_resolve_envelope_with_event_custom_smtp_and_reply_to_list` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_081_resolve_envelope.py` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) | Pass |
| V2-081-WB-04 | P4 | `test_resolve_envelope_without_event` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_081_resolve_envelope.py` | L112→L113 (Đúng) | Pass |
