# V2-376 · `Schedule.previous_schedule` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/schedule.py` (dòng 114–118)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_376_Schedule_previous_schedule.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-376-WB-01 | `START → 1 → 3 → EXIT` | L116→L118 (Sai) |
| P2 | V2-376-WB-02 | `START → 1 → 2 → 3 → EXIT` | L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-376-WB-01 | P1 | `test_previous_schedule_without_published_skips_published_filter` | prev = SimpleNamespace(pk=1); query = _DummyScheduleQuery(result=prev); schedule = SimpleNamespace(pk=3, published=None, event=SimpleNamespace(schedules=query)) (+1 thiết lập) | assert result is prev; assert query.calls == [('exclude', {'pk': 3}), ('order_by', ('-published',))] | L116→L118 (Sai) | Pass |
| V2-376-WB-02 | P2 | `test_previous_schedule_with_published_filters_earlier` | published = dt.datetime(2025, 5, 1, 12, 0, tzinfo=dt.timezone.utc); prev = SimpleNamespace(pk=1); query = _DummyScheduleQuery(result=prev) (+2 thiết lập) | assert result is prev; assert query.calls == [('exclude', {'pk': 2}), ('filter', {'published__lt': published}), ('order_by', ('-publ… | L116→L117 (Đúng) | Pass |
