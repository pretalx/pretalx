# V2-205 · `ScheduleNoJsView.get_schedule_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 279–292)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_205_ScheduleNoJsView_get_schedule_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-205-WB-01 | `START → 1 → 2 → 4 → EXIT` | L287→L292 (thoát vòng lặp) |
| P2 | V2-205-WB-02 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L287→L288 (lặp); L287→L292 (thoát vòng lặp) |
| P3 | V2-205-WB-03 | `START → 1 → 2 → 3 → 2 → 4 → EXIT` | L287→L288 (lặp); L287→L292 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-205-WB-01 | P1 | `test_c2_loop_zero_iterations` | sched = SimpleNamespace(version='1.0'); view = SimpleNamespace(get_object=MagicMock(return_value=sched)) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': []} | L287→L292 (thoát vòng lặp) | Pass |
| V2-205-WB-02 | P2 | `test_c2_loop_one_iteration` | sched = SimpleNamespace(version=None); t1 = _make_talk('t1', 10, 1, 1); view = SimpleNamespace(get_object=MagicMock(return_value=sched)) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': [{'index': 1, 'talks': [t1]}]} | L287→L288 (lặp); L287→L292 (thoát vòng lặp) | Pass |
| V2-205-WB-03 | P3 | `test_c2_loop_two_iterations` | sched = SimpleNamespace(version='2.0'); t1 = _make_talk('t1', 10, None, 2); t2 = _make_talk('t2', 5, 0, 1) (+2 thiết lập) | assert ScheduleNoJsView.get_schedule_data(view) == {'data': [{'index': 1, 'talks': [t2, t1]}, {'index': 2, 't… | L287→L288 (lặp); L287→L292 (thoát vòng lặp) | Pass |
