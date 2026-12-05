# U211 · `apply_date_edit` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/domain/event.py` (dòng 361–391)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U211_apply_date_edit.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U211-BB-05 | Biên | talk xếp lịch: 0 | wip_schedule không có slot nào có start | old: 2026-06-10→06-12; new: 2026-06-11→06-12 | Return None sớm; không gọi _move_slots; không thay đổi Availability | Đúng như kết quả mong đợi | Pass |
| U211-BB-06 | Biên | start_delta=0, end_delta=0 | old=new 06-10→06-12 | new 06-10→06-12 | Không thay đổi gì | Đúng như kết quả mong đợi | Pass |
| U211-BB-07 | Cận biên | start_delta=+1 ngày, end_delta=0 → shortened | slot A start 2026-06-10 10:00, slot B 2026-06-11 10:00; Availability 06-10 09:00-17:00; old 06-10→06-12 | new 06-11→06-12 | Không gọi _move_slots; slot A có start=None,end=None,room=None; slot B giữ nguyên; Availability 06-10 bị xoá | Đúng như kết quả mong đợi | Pass |
| U211-BB-08 | Cận biên | end_delta=-1 ngày, start_delta=0 → shortened | slot C start 2026-06-12 10:00; old 06-10→06-12 | new 06-10→06-11 | slot C bị bỏ xếp (start/end/room=None); slot ngày 06-10, 06-11 giữ nguyên | Đúng như kết quả mong đợi | Pass |
| U211-BB-09 | Cận biên | end_delta=+1 ngày (dài hơn) | 1 slot 06-12; old 06-10→06-12 | new 06-10→06-13 | Không gọi _move_slots; không bỏ xếp slot nào; Availability không đổi | Đúng như kết quả mong đợi | Pass |
| U211-BB-10 | Cận biên | start_delta=-1 ngày (dài hơn) | old 06-10→06-12 | new 06-09→06-12 | Không thay đổi slot/Availability | Đúng như kết quả mong đợi | Pass |
