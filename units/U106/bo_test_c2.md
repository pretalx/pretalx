# U106 · `EventForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 191–248)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U106_EventForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U106-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L207→L209 (Sai); L209→L210 (Đúng); L211→L212 (Đúng); L228→L229 (Đúng) |
| P2 | U106-WB-02 | `START → 1 → 2 → 3 → 5 → 7 → 9 → EXIT` | L207→L208 (Đúng); L209→L211 (Sai); L211→L216 (Sai); L228→L245 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U106-WB-01 | P1 | Kịch bản dựng trong test: event form init with fonts tracks custom domain and non admin | assert "featured_sessions_text" in form.fields; assert form.fields["slug"].widget.addon_before == "https://conf.example.com/"; assert form.fields["slug"].disabled is True; … (+4 assert) | L207→L209 (Sai); L209→L210 (Đúng); L211→L212 (Đúng); L228→L229 (Đúng) | Pass |
| U106-WB-02 | P2 | Kịch bản dựng trong test: event form init without fonts tracks featured and as admin | assert "featured_sessions_text" not in form.fields; assert form.fields["slug"].disabled is False; assert "heading_font" not in form.fields; … (+2 assert) | L207→L208 (Đúng); L209→L211 (Sai); L211→L216 (Sai); L228→L245 (Sai) | Pass |
