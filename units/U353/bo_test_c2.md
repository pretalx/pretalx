# U353 · `render_template_to_mail` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/render.py` (dòng 119–148)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U353_render_template_to_mail.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U353-WB-01 | `START → 1 → 3 → EXIT` | L132→L137 (Sai) |
| P2 | U353-WB-02 | `START → 1 → 2 → EXIT` | L132→L133 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U353-WB-01 | P1 | Kịch bản dựng trong test: delegates and copies envelope | assert result is fake_mail; assert captured == { "subject_template": "Subj", "text_template": "Body", "event": template.event, "locale": "de", "safe_extra_context": {"a": 1}, "context_kwargs": {"user": "u"}, }; assert fake_mail.template is template; … (+2 assert) | L132→L137 (Sai) | Pass |
| U353-WB-02 | P2 | Kịch bản dựng trong test: rejects unsaved template | ném ValueError | L132→L133 (Đúng) | Pass |
