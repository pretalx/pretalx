# V2-205 · `ScheduleNoJsView.get_schedule_data` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 279–292)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_205_ScheduleNoJsView_get_schedule_data.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-205-BB-04 | Biên | `len(data) = 0` (min, 0 ngày) | `ScheduleData.data = []` | `ScheduleNoJsView.get_schedule_data(view)` | `{"data": []}` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-05 | Cận biên | `len(data) = 1` (min+1, 1 ngày) | `ScheduleData.data` có 1 ngày, 1 phòng rỗng | `ScheduleNoJsView.get_schedule_data(view)` | `{"data": [{"index": 1, "talks": []}]}` | Đúng như kết quả mong đợi | Pass |
| V2-205-BB-06 | Cận biên | `len(data) = 2` (lặp nhiều lần, 2 ngày) | `ScheduleData.data` có 2 ngày, mỗi ngày có talk | `ScheduleNoJsView.get_schedule_data(view)` | Cả 2 ngày đều bỏ `"rooms"` và có `"talks"` đã sắp xếp | Đúng như kết quả mong đợi | Pass |
