# U217 · `ScheduleAvailabilities.get` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 358–371)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U217_ScheduleAvailabilities_get.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| phòng visible của event | R0: 0 phòng; R1: ≥1 phòng visible | RH: phòng hidden (bị loại) | số phòng: 0, 1, 2 |
| availability của phòng | A1: có ≥1 khoảng; A0: không có | - | không có biên số – chỉ phân hoạch |
| merged_speaker_availabilities(wip_schedule) | M0: rỗng; M1: có talk với availability | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U217-BB-01 | phòng visible: R1; availability phòng: A1; speaker availabilities: M1 | user orga quyền schedule.release_schedule; GET ScheduleAvailabilities; R1 pk=5 visible có availability 09:00-18:00; talk slot pk=7 có speaker availability 10:00-12:00 | GET | 200 JSON {'rooms': {'5': [{'start':..09:00..,'end':..18:00..}]}, 'talks': {'7': [{'start':..10:00..,'end':..12:00..}]}} (serialize full=False, không có id/allDay) | Đúng như kết quả mong đợi | Pass |
| U217-BB-02 | phòng visible: R1; availability phòng: A0; speaker availabilities: M0 | user orga quyền schedule.release_schedule; GET ScheduleAvailabilities; R1 pk=5 visible không có availability; không có talk nào có speaker availability | GET | 200 JSON {'talks': {}, 'rooms': {'5': []}} (union rỗng) | Đúng như kết quả mong đợi | Pass |
| U217-BB-03 | phòng: RH | user orga quyền schedule.release_schedule; GET ScheduleAvailabilities; R1 visible, R2 hidden | GET | rooms chỉ có khoá R1.pk, không có R2.pk | Đúng như kết quả mong đợi | Pass |
