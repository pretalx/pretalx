# U078 · `resolve_envelope` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 102–127)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U078_resolve_envelope.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U078-WB-01 | `START → 1 → 3 → 4 → 5 → 7 → 8 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) |
| P2 | U078-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → EXIT` | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) |
| P3 | U078-WB-03 | `START → 1 → 3 → 4 → 5 → 7 → 9 → EXIT` | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) |
| P4 | U078-WB-04 | `START → 1 → 2 → EXIT` | L112→L113 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U078-WB-01 | P1 | Kịch bản dựng trong test: with custom smtp empty mail from and event reply to | assert sender == "PyCon <global@pretalx.org>"; assert reply_to == ["PyCon <team@pycon.org>"] | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L124 (Đúng) | Pass |
| U078-WB-02 | P2 | Kịch bản dựng trong test: with event falls back to event email and formats str | assert sender == "PyCon <global@pretalx.org>"; assert reply_to == ["PyCon <orga@pycon.org>"]; assert backend == "default-backend" | L112→L115 (Sai); L117→L120 (Sai); L121→L122 (Đúng); L123→L124 (Đúng) | Pass |
| U078-WB-03 | P3 | Kịch bản dựng trong test: with event custom smtp and reply to list | assert sender == "PyCon <custom@pycon.org>"; assert reply_to == ["r1@pycon.org"]; assert backend == "custom-backend" | L112→L115 (Sai); L117→L118 (Đúng); L121→L123 (Sai); L123→L126 (Sai) | Pass |
| U078-WB-04 | P4 | Kịch bản dựng trong test: without event | assert sender == "pretalx <noreply@pretalx.org>"; assert reply_to == ["a@x.org", "b@x.org"]; assert backend == "default-backend" | L112→L113 (Đúng) | Pass |
