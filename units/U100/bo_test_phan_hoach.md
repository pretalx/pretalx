# U100 · `get_all_talk_warnings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 171–236)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U100_get_all_talk_warnings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [schedule, ids, filter_updated] → talks của schedule (submission/start/room khác null) | P1: có talk; P2: không có talk |  | số talk: 0, 1, 2 |
| filter_updated | P1: None (full scan); P2: datetime (subset) |  | talk.updated: filter-1s, =filter, filter+1s |
| feature flag attendee_signup | P1: bật; P2: tắt |  | không có biên số – chỉ phân hoạch |
| event.cfp.request_availabilities | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| slot break (submission null) | P1: có, chồng với talk |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U100-BB-01 | talks: P1; filter: P1; flag: P1; request_avail: P1; break: P1 | attendee_signup bật; request_availabilities=True; T1 10:00-11:00 room 'Hall' (capacity 10, không availability) requires_signup, signup capacity 20; speaker X avail 12:00-18:00; break 10:30-11:00 cùng room | get_all_talk_warnings(sch, filter_updated=None) | result chỉ có khóa T1 (break không là khóa); result[T1] gồm 'signup_room_too_small', 'room_overlap' và 'X is not available at the scheduled time.' | Đúng như kết quả mong đợi | Pass |
| U100-BB-02 | talks: P1; filter: P2; flag: P2; request_avail: P2 | attendee_signup tắt; request_availabilities=False; T1 10:00-11:00 (updated 12:00:05) chồng T2 10:30-11:30 cùng room (updated 2026-05-01); speaker của T1 avail không chứa T1 | filter_updated=2026-06-01 12:00:00 | result chỉ có T1 với đúng cảnh báo 'room_overlap'; T2 không có trong result; không có cảnh báo availability speaker, không có signup | Đúng như kết quả mong đợi | Pass |
