# U349 · `EventForm._init_attendee_signup_fields` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 250–268)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U349_EventForm__init_attendee_signup_fields.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U349-WB-01 | `START → 1 → 3 → EXIT` | L260→L263 (Sai) |
| P2 | U349-WB-02 | `START → 1 → 2 → EXIT` | L260→L261 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U349-WB-01 | P1 | Kịch bản dựng trong test: event form init with fonts tracks custom domain and non admin | assert "featured_sessions_text" in form.fields; assert form.fields["slug"].widget.addon_before == "https://conf.example.com/"; assert form.fields["slug"].disabled is True; … (+4 assert) | L260→L263 (Sai) | Pass |
| U349-WB-02 | P2 | Kịch bản dựng trong test: event form init without fonts tracks featured and as admin | assert "featured_sessions_text" not in form.fields; assert form.fields["slug"].disabled is False; assert "heading_font" not in form.fields; … (+2 assert) | L260→L261 (Đúng) | Pass |
