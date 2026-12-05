# U028 · `get_talk_warnings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 20–135)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U028_get_talk_warnings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| talk.start / submission / room | P1: đều có | P2: start None; P3: submission None; P4: room None | không có biên số – chỉ phân hoạch |
| schedule.use_room_availabilities | P1: True; P2: False |  | không có biên số – chỉ phân hoạch |
| room_avails | P1: None (đọc talk.room.full_availability); P2: [] (không ràng buộc); P3: có avail chứa talk; P4: có avail không chứa talk |  | talk.end so với avail.end: -1 phút, =, +1 phút |
| room_overlap_ids | P1: None (truy vấn DB); P2: set chứa talk.pk; P3: set không chứa |  | slot khác: end=talk.start (kề), end=talk.start+1s |
| with_speakers & speaker.full_availability | P1: with_speakers=False; P2: speaker không avail; P3: avail chứa talk; P4: avail không chứa |  | không có biên số – chỉ phân hoạch |
| speaker_overlaps_by_talk | P1: None (DB); P2: chứa speaker.pk; P3: không chứa |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U028-BB-01 | talk: P1; use_room: P1; room_avails: P1; room_overlap: P1; speaker: P3; speaker_overlaps: P1 | Flag attendee_signup tắt; schedule.use_room_availabilities=True; room 'Hall' full_availability 09:00-17:00; talk 10:00-11:00 speaker Jane avail 09:00-18:00; không slot nào khác | get_talk_warnings(sch, talk, with_speakers=True, room_avails=None, room_overlap_ids=None, speaker_overlaps_by_talk=None) | [] (không cảnh báo) | Đúng như kết quả mong đợi | Pass |
| U028-BB-02 | talk: P1; use_room: P2; room_avails: P2; room_overlap: P2; speaker: P4; speaker_overlaps: P2 | Flag tắt; use_room_availabilities=False; talk 10:00-11:00; Jane avail 12:00-18:00 | with_speakers=True, room_avails=[], room_overlap_ids={talk.pk}, speaker_overlaps_by_talk={talk.pk:{jane.pk}} | Đúng 3 cảnh báo theo thứ tự: {'type':'room_overlap','message':'Another session in the same room overlaps with this one.'}; {'type':'speaker','speaker':{'name':'Jane','code':...},'message':'Jane is not available at the scheduled time.'}; {'type':'speaker','message':'Jane is scheduled for another session at the same time.'} | Đúng như kết quả mong đợi | Pass |
| U028-BB-03 | talk: P1; use_room: P1; room_avails: P4; room_overlap: P3; speaker: P2; speaker_overlaps: P3 | Flag tắt; use_room_availabilities=True; talk 10:00-11:00; speaker Jane không có availability | room_avails=[Availability 12:00-17:00], room_overlap_ids=set(), speaker_overlaps_by_talk={} | Đúng 1 cảnh báo {'type':'room','message':'Room “Hall” is not available at the scheduled time.','url': submission.orga_urls.base} | Đúng như kết quả mong đợi | Pass |
| U028-BB-04 | talk: P1; use_room: P1; room_avails: P3; room_overlap: P3; speaker: P1; speaker_overlaps: P3 | Flag tắt; use_room_availabilities=True; talk 10:00-11:00; Jane avail 12:00-18:00 | with_speakers=False, room_avails=[Availability 09:00-17:00], room_overlap_ids=set(), speaker_overlaps_by_talk={} | [] (không cảnh báo room, không cảnh báo availability speaker vì with_speakers=False) | Đúng như kết quả mong đợi | Pass |
| U028-BB-05 | talk: P2 | talk.start=None | get_talk_warnings(sch, talk) | [] | Đúng như kết quả mong đợi | Pass |
| U028-BB-06 | talk: P3 | Slot break submission=None | get_talk_warnings(sch, talk) | [] | Đúng như kết quả mong đợi | Pass |
| U028-BB-07 | talk: P4 | room=None | get_talk_warnings(sch, talk) | [] | Đúng như kết quả mong đợi | Pass |
