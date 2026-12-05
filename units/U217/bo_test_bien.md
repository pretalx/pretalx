# U217 · `ScheduleAvailabilities.get` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 358–371)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U217_ScheduleAvailabilities_get.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U217-BB-04 | Biên | phòng visible: R0 / số phòng=0 (min); speaker availabilities: M0 | user orga quyền schedule.release_schedule; GET ScheduleAvailabilities; event không có phòng, không có talk | GET | 200 JSON {'talks': {}, 'rooms': {}} | Đúng như kết quả mong đợi | Pass |
| U217-BB-05 | Cận biên | phòng visible: R1 / số phòng=1 (min+1); availability phòng: A1 | user orga quyền schedule.release_schedule; GET ScheduleAvailabilities; R1 pk=5 có 2 availability không chồng nhau | GET | rooms == {'5': [2 dict serialize(full=False)]} (chỉ start/end, không có id/allDay) | Đúng như kết quả mong đợi | Pass |
