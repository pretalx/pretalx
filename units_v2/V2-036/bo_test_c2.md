# V2-036 · `EventDashboardView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/dashboard.py` (dòng 314–466)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_036_EventDashboardView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-036-WB-01 | `START → 1 → 2 → 7 → 8 → 9 → 10 → 11 → 12 → 14 → EXIT` | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) |
| P2 | V2-036-WB-02 | `START → 1 → 3 → 4 → 7 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) |
| P3 | V2-036-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |
| P4 | V2-036-WB-04 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 13 → 14 → EXIT` | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-036-WB-01 | P1 | `test_dashboard_get_context_data_before_event_with_talks_and_speakers` | event = _make_dashboard_event(is_public=False, date_from=date(2025, 5, 10), date_to=date(…; view = _setup_dashboard_context(monkeypatch, event, datetime(2025, 5, 5, 12, 0, tzinfo=ti…; ctx = view.get_context_data() | assert ctx['activation_blockers'] == ['blocker-1']; assert ctx['attention_items'] == ['att']; assert any((t['large'] == 5 and t['priority'] == 10 for t in ctx['tiles'])) (+1 assert) | L332→L333 (Đúng); L372→L373 (Đúng); L400→L401 (Đúng); L426→L427 (Đúng) | Pass |
| V2-036-WB-02 | P2 | `test_dashboard_get_context_data_after_event_no_talks_no_submissions` | event = _make_dashboard_event(is_public=True, date_from=date(2025, 5, 10), date_to=date(2…; view = _setup_dashboard_context(monkeypatch, event, datetime(2025, 5, 15, 12, 0, tzinfo=t…; ctx = view.get_context_data() | assert ctx['activation_blockers'] == []; assert any((t['large'] == 3 and t['priority'] == 80 for t in ctx['tiles'])); assert any((t['large'] == 7 and t['priority'] == 60 for t in ctx['tiles'])) | L332→L343 (Sai); L343→L344 (Đúng); L372→L400 (Sai); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-03 | P3 | `test_dashboard_get_context_data_during_event[date_from0-date_to0-True]` | Tham số (date_from, date_to, expect_running) = (date(2025, 5, 10), date(2025, 5, 12), True); event = _make_dashboard_event(is_public=True, date_from=date_from, date_to=date_to, talk_…; view = _setup_dashboard_context(mo… | assert ctx['running_day'] == 2; assert ctx['running_day_total'] == 3; assert 'running_day' not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L355 (Đúng); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
| V2-036-WB-04 | P4 | `test_dashboard_get_context_data_during_event[date_from1-date_to1-False]` | Tham số (date_from, date_to, expect_running) = (date(2025, 5, 11), date(2025, 5, 11), False); event = _make_dashboard_event(is_public=True, date_from=date_from, date_to=date_to, talk_…; view = _setup_dashboard_context(m… | assert ctx['running_day'] == 2; assert ctx['running_day_total'] == 3; assert 'running_day' not in ctx | L332→L343 (Sai); L343→L354 (Sai); L354→L358 (Sai); L372→L373 (Đúng); L400→L425 (Sai); L426→L436 (Sai) | Pass |
