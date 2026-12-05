# U176 · `TalkSlot.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 138–154)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U176_TalkSlot_clean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| start | P1: None; P2: trong [datetime_from, datetime_to] | P3: < datetime_from; P4: > datetime_to | datetime_from-1s, =, +1s |
| end | P1: None; P2: trong khoảng event và >= start | P3: > datetime_to; P4: < start | end: start-1s, =start, start+1s |
| room | P1: None; P2: room hiển thị | P3: room hidden | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U176-BB-01 | start: P2; end: P2; room: P2 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; room hiển thị | start=06-10 10:00, end=06-10 11:00 | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U176-BB-02 | start: P1; end: P1; room: P1 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=None, end=None, room=None | Không ném lỗi | Đúng như kết quả mong đợi | Pass |
| U176-BB-03 | start: P4 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12 | start=06-13 10:00, end=None, room=None | ValidationError {'start': ['Scheduled times cannot be after the event ends.']} | Đúng như kết quả mong đợi | Pass |
| U176-BB-04 | room: P3 | Event tz Europe/Berlin, date_from=2026-06-10, date_to=2026-06-12; Room hidden=True | start=06-10 10:00, end=06-10 11:00 | ValidationError {'room': [ROOM_HIDDEN_ERROR]} | Đúng như kết quả mong đợi | Pass |
