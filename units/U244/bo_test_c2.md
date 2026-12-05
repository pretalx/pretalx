# U244 · `MailTemplateForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 19–29)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U244_MailTemplateForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U244-WB-01 | `START → 1 → 3 → 5 → EXIT` | L21→L23 (Sai); L26→L28 (Sai) |
| P2 | U244-WB-02 | `START → 1 → 2 → EXIT` | L21→L22 (Đúng) |
| P3 | U244-WB-03 | `START → 1 → 3 → 4 → EXIT` | L21→L23 (Sai); L26→L27 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U244-WB-01 | P1 | Kịch bản dựng trong test: mail template form init preserves existing instance event | assert form.instance.event is None | L21→L23 (Sai); L26→L28 (Sai) | Pass |
| U244-WB-02 | P2 | Kịch bản dựng trong test: mail template form init requires event | ném TypeError | L21→L22 (Đúng) | Pass |
| U244-WB-03 | P3 | Kịch bản dựng trong test: mail template form init sets event and required fields | assert form.event is event; assert captured["kwargs"]["locales"] == ["en", "de"]; assert form.instance.event is event; … (+2 assert) | L21→L23 (Sai); L26→L27 (Đúng) | Pass |
