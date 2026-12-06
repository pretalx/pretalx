# V2-080 · `EventForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 191–248)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_080_EventForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-080-WB-01 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 10 → EXIT` | L207→L209 (Sai); L209→L210 (Đúng); L211→L212 (Đúng); L228→L229 (Đúng) |
| P2 | V2-080-WB-02 | `START → 1 → 2 → 3 → 5 → 7 → 9 → 10 → EXIT` | L207→L208 (Đúng); L209→L211 (Sai); L211→L216 (Sai); L228→L245 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-080-WB-01 | P1 | `test_event_form_init_with_fonts_tracks_custom_domain_and_non_admin` | instance = _make_event_instance(show_featured='always', custom_domain='https://conf.examp…; form = event_forms.EventForm(instance=instance, is_administrator=False) | assert 'featured_sessions_text' in form.fields; assert form.fields['slug'].widget.addon_before == 'https://conf.example.com/'; assert form.fields['slug'].disabled is True (+4 assert) | L207→L209 (Sai); L209→L210 (Đúng); L211→L212 (Đúng); L228→L229 (Đúng) | Pass |
| V2-080-WB-02 | P2 | `test_event_form_init_without_fonts_tracks_featured_and_as_admin` | instance = _make_event_instance(show_featured='never', custom_domain='', use_tracks=False); form = event_forms.EventForm(instance=instance, is_administrator=True) | assert 'featured_sessions_text' not in form.fields; assert form.fields['slug'].disabled is False; assert 'heading_font' not in form.fields (+2 assert) | L207→L208 (Đúng); L209→L211 (Sai); L211→L216 (Sai); L228→L245 (Sai) | Pass |
