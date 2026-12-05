# V2-167 · `apply_timezone_edit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 408–421)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_167_apply_timezone_edit.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-167-BB-05 | Biên | talks: 0 slot (`start != None`) | `wip_schedule.talks` rỗng | `event(tz=UTC+00:00)`, `old_event(tz=UTC+00:01)` | Không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-06 | Cận biên | talks: 1 slot (`start != None`); offset: `+1 phút` | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC)`, `old_event(tz=UTC+00:01)` | Gọi `_move_slots(event, timedelta(minutes=1), past=True)` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-07 | Biên | offset: `0 phút` (`delta == 0`) | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC)`, `old_event(tz=UTC)` | Không gọi `_move_slots`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-167-BB-08 | Cận biên | offset: `-1 phút` (`delta == -1m`) | `first_slot.start = 2026-06-10 10:00:00+00:00` | `event(tz=UTC+00:01)`, `old_event(tz=UTC)` | Gọi `_move_slots(event, timedelta(minutes=-1), past=True)` | Đúng như kết quả mong đợi | Pass |
