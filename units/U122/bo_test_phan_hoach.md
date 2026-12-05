# U122 · `serialize_slot` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 243–277)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U122_serialize_slot.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| slot.submission | S1: None (break/blocker); S2: có submission | - | không có biên số – chỉ phân hoạch |
| slot.description | E1: có giá trị; E2: None/rỗng → title '' | - | không có biên số – chỉ phân hoạch |
| slot.room | R1: có room; R2: None | - | không có biên số – chỉ phân hoạch |
| slot.start / slot.end | T1: có start; T2: start None | - | không có biên số – chỉ phân hoạch |
| submission.track | K1: có track; K2: None | - | không có biên số – chỉ phân hoạch |
| submission.duration | U1: None → default_duration; U2: số > 0 | U3: 0 (falsy) | 0, 1, 30 (nom) |
| warnings | W1: None → []; W2: list khác rỗng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U122-BB-01 | slot.submission: S1; slot.description: E1; slot.room: R1; slot.start: T1 | event E (tz Europe/Berlin), schedule wip, room R1 (pk=5); slot break description='Coffee', start 2026-12-10T10:00Z, end 10:30Z | serialize_slot(slot) | Trả đúng dict serialize_break: 9 khoá id,title,description(''),room=5,start/end isoformat UTC,duration=30,updated,slot_type='break'; không có khoá 'speakers' | Đúng như kết quả mong đợi | Pass |
| U122-BB-02 | slot.submission: S1; slot.description: E2; slot.room: R2; slot.start: T2 | event E (tz Europe/Berlin), schedule wip, room R1 (pk=5); slot break description=None, room=None, start=None, end=None | serialize_slot(slot) | title='', room=None, start=None, end=None | Đúng như kết quả mong đợi | Pass |
| U122-BB-03 | slot.submission: S2; submission.track: K1; submission.duration: U2; warnings: W1; slot.room: R1; slot.start: T1 | event E (tz Europe/Berlin), schedule wip, room R1 (pk=5); talk slot của submission ABC (title 'Talk', 2 speaker 'A','B' sorted, track 'T' màu '#ff0000', duration 30), start 10:00Z | serialize_slot(slot) | Dict gộp base + submission: title='Talk', speakers=[{'name':'A'},{'name':'B'}], track={'name':'T','color':'#ff0000'}, duration=30, room=5, start=local_start.isoformat() (+01:00), url=ABC.orga_urls.base, warnings=[] | Đúng như kết quả mong đợi | Pass |
| U122-BB-04 | slot.submission: S2; submission.track: K2; submission.duration: U1; warnings: W2; slot.room: R2; slot.start: T2 | event E (tz Europe/Berlin), schedule wip; talk slot của submission ABC chưa xếp lịch (start=None, end=None, room=None); ABC không có track; ABC.duration=None, submission_type.default_duration=45 | serialize_slot(slot, warnings=[{'type':'room_overlap','message':'x'}]) | track=None; duration=45; room=None, start=None, end=None; warnings == [{'type':'room_overlap','message':'x'}]; các khoá submission (title, speakers, url...) vẫn có | Đúng như kết quả mong đợi | Pass |
