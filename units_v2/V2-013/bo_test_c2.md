# V2-013 · `TalkSlotViewSet.get_queryset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/schedule.py` (dòng 312–379)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_013_TalkSlotViewSet_get_queryset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 24`, `E = 32`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-013-WB-01 | `START → 1 → 2 → EXIT` | L313→L314 (Đúng) |
| P2 | V2-013-WB-02 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 12 → 14 → 18 → 20 → 21 → 22 → EXIT ; START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 12 → 14 → 18 → 20 → 22 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) |
| P3 | V2-013-WB-03 | `START → 1 → 3 → 4 → 6 → 7 → 9 → 10 → 12 → 13 → 14 → 15 → 16 → 18 → 20 → 22 → EXIT` | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) |
| P4 | V2-013-WB-04 | `START → 1 → 3 → 5 → 6 → 11 → 12 → 13 → 14 → 15 → 17 → 18 → 19 → EXIT` | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-013-WB-01 | P1 | `test_talk_slot_get_queryset_returns_default_without_event` | view, _, _, _, sentinel_qs = _make_talk_slot_view(monkeypatch, event=False) | assert view.get_queryset() is sentinel_qs | L313→L314 (Đúng) | Pass |
| V2-013-WB-02 | P2 | `test_talk_slot_get_queryset_list_public_unexpanded_filters_current_schedule` | view, query, submission_query, current_schedule, _ = _make_talk_slot_view(monkeypatch, is…; result = view.get_queryset() | assert result is query; assert submission_query.only_args == ('code', 'duration', 'submission_type', 'event'); assert query.filter_kwargs == {'schedule': current_schedule} | L313→L316 (Sai); L316→L319 (Sai); L326→L327 (Đúng); L328→L329 (Đúng); L350→L356 (Sai); L356→L365 (Sai); L365→L371 (Sai); L376→L377 (Đúng) | Pass |
| V2-013-WB-03 | P3 | `test_talk_slot_get_queryset_list_orga_expanded_with_active_filter` | view, query, submission_query, _, _ = _make_talk_slot_view(monkeypatch, is_orga=True, act…; result = view.get_queryset() | assert result is query; assert query.filter_kwargs == {'schedule__event': view.event}; assert submission_query.select_related_calls == [('event', 'submission_type', 'track')] (+2 assert) | L313→L316 (Sai); L316→L317 (Đúng); L326→L327 (Đúng); L328→L333 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L361 (Đúng); L365→L371 (Sai); L376→L379 (Sai) | Pass |
| V2-013-WB-04 | P4 | `test_talk_slot_get_queryset_retrieve_expanded` | view, query, _, _, _ = _make_talk_slot_view(monkeypatch, is_orga=False, action='retrieve'…; result = view.get_queryset() | assert result is query; assert ('submission', 'submission__event', 'submission__submission_type', 'submission__track', 'schedule__eve…; assert ('submission__track',) in query.select_related_calls (+1 assert) | L313→L316 (Sai); L316→L319 (Sai); L326→L342 (Sai); L350→L351 (Đúng); L356→L359 (Đúng); L360→L363 (Sai); L365→L366 (Đúng) | Pass |
