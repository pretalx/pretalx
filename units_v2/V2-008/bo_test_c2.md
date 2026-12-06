# V2-008 · `ScheduleData.data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/interfaces/exporters.py` (dòng 65–147)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_008_ScheduleData_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 36`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-008-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 8 → 22 → 23 → 22 → 24 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 11 → 12 → 13 → 14 → 8 → 22 → 23 → 22 → 24 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 11 → 13 → 15 → 16 → 18 → 19 → 20 → 8 → 22 → 23 → 22 → 24 → EXIT ; START → 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 11 → 13 → 15 → 17 → 18 → 20 → 21 → 8 → 22 → 23 → 22 → 24 → EXIT` | L85→L86 (Đúng); L87→L88 (Đúng); L89→L90 (Đúng); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L117 (Đúng); L112→L118 (Sai); L119→L120 (Đúng); L119→L121 (Sai); L122→L123 (Đúng); L122→L124 (Sai); L124→L125 (Đúng); L124→L134 (Sai); L135→L136 (Đúng); L135→L137 (Sai); L137→L111 (Sai); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) |
| P2 | V2-008-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 11 → 13 → 15 → 16 → 18 → 19 → 20 → 21 → 8 → 22 → 23 → 22 → 24 → EXIT` | L85→L87 (Sai); L87→L89 (Sai); L89→L91 (Sai); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L118 (Sai); L119→L121 (Sai); L122→L124 (Sai); L124→L125 (Đúng); L135→L136 (Đúng); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-008-WB-01 | P1 | `test_schedule_data_groups_sorts_and_filters_talks` | tz = ZoneInfo('UTC'); event = _make_event(signup=True); room_a = _make_room(room_id=10, name='Room A', position=2) (+16 thiết lập) | assert len(days) == 2; assert len(annotated_calls) == 1; assert ('filter', (), {'is_visible': True}) in talks_query.calls (+9 assert) | L85→L86 (Đúng); L87→L88 (Đúng); L89→L90 (Đúng); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L117 (Đúng); L112→L118 (Sai); L119→L120 (Đúng); L119→L121 (Sai); L122→L123 (Đúng); L122→L124 (Sai); L124→L125 (Đúng); L124→L134 (Sai); L135→L136 (Đúng); L135→L137 (Sai); L137→L111 (Sai); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |
| V2-008-WB-02 | P2 | `test_schedule_data_with_accepted_and_breaks_and_no_optional_flags` | tz = ZoneInfo('UTC'); event = _make_event(signup=False); room = _make_room(room_id=1, name='Main', position=1) (+5 thiết lập) | assert ('all',) in talks_query.calls; assert not any((c[0] == 'prefetch_related' for c in talks_query.calls)); assert len(days[0]['rooms'][0]['talks']) == 1 | L85→L87 (Sai); L87→L89 (Sai); L89→L91 (Sai); L111→L112 (lặp); L111→L140 (thoát vòng lặp); L112→L118 (Sai); L119→L121 (Sai); L122→L124 (Sai); L124→L125 (Đúng); L135→L136 (Đúng); L137→L138 (Đúng); L140→L141 (lặp); L140→L147 (thoát vòng lặp) | Pass |
