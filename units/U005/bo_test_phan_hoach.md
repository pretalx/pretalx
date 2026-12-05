# U005 · `_deserialize_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 63–163)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U005_deserialize_changes.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| serialized new_talks/canceled_talks item | P1: id slot tồn tại + code tồn tại trong event; P2: code None | P3: id slot không tồn tại; P4: code thuộc event khác/không tồn tại | số item: 0, 1 |
| serialized moved_talks item | P1: code tồn tại; P2: thiếu khóa old_room/new_room | P3: code None; P4: code không tìm thấy; P5: thiếu khóa new_info | không có biên số – chỉ phân hoạch |
| room id trong moved | P1: room của event | P2: room event khác/không tồn tại | không có biên số – chỉ phân hoạch |
| new_slot_id | P1: tồn tại; P2: None | P3: không tồn tại | không có biên số – chỉ phân hoạch |
| old_start/new_start | P1: chuỗi ISO; P2: None/'' |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U005-BB-01 | new_canceled: P1; moved: P1; room: P1; new_slot: P1; start: P1 | Event E: slot S1 (id 5) của submission ABC, room R1,R2 của E, slot 9 | new_talks=[{'id':5,'submission_code':'ABC'}], canceled_talks=[{'id':5,'submission_code':'ABC'}], moved=[{'submission_code':'ABC','old_start':'2026-06-10T10:00:00+02:00','new_start':'2026-06-10T11:00:00+02:00','old_room':R1.id,'new_room':R2.id,'new_info':'x','new_slot_id':9}] | new_talks==[S1], canceled_talks==[S1] (submission là object ABC có sorted_speakers); moved_talks==[{'submission':ABC,'old_start':datetime(10:00+02),'new_start':datetime(11:00+02),'old_room':R1,'new_room':R2,'new_info':'x','new_slot':slot9}] | Đúng như kết quả mong đợi | Pass |
| U005-BB-02 | new_canceled: P2; moved: P2; new_slot: P2; start: P2 | Slot S2 id 6 không submission; submission ABC của E | new_talks=[{'id':6,'submission_code':None}]; moved=[{'submission_code':'ABC','old_start':None,'new_start':'','new_info':'x','new_slot_id':None}] (không có khóa old_room/new_room) | new_talks==[S2]; moved_talks==[{'submission':ABC,'old_start':None,'new_start':None,'old_room':None,'new_room':None,'new_info':'x','new_slot':None}] | Đúng như kết quả mong đợi | Pass |
| U005-BB-03 | new_canceled: P3 |  | new_talks=[{'id':999999,'submission_code':'ABC'}] | new_talks==[] (bị bỏ qua) | Đúng như kết quả mong đợi | Pass |
| U005-BB-04 | new_canceled: P4 | ABC là submission của slot 5; code 'XYZ' không có trong E | event=E, new_talks=[{'id':5,'submission_code':'XYZ'}] | Slot vẫn được thêm, giữ submission gốc | Đúng như kết quả mong đợi | Pass |
| U005-BB-05 | moved: P3 |  | moved item submission_code=None (các khóa khác hợp lệ) | moved_talks==[] | Đúng như kết quả mong đợi | Pass |
| U005-BB-06 | moved: P4 |  | moved item submission_code='NOPE' | moved_talks==[] | Đúng như kết quả mong đợi | Pass |
| U005-BB-07 | moved: P5 |  | moved item thiếu khóa 'new_info' (code ABC hợp lệ) | KeyError('new_info') [NGHI LỖI: dùng item['new_info'] trong khi old_room/new_room dùng .get – không nhất quán với dữ liệu thiếu khóa] | XFAIL (NGHI LỖI: dùng item['new_info'] trong khi old_room/new_room dùng .get – không nhất quán với dữ liệu thiếu khóa) | XFAIL |
| U005-BB-08 | room: P2 | Room R9 thuộc event khác | moved item code ABC, new_room=R9.id | new_room=None | Đúng như kết quả mong đợi | Pass |
| U005-BB-09 | new_slot: P3 |  | moved item code ABC, new_slot_id=999999 | new_slot=None | Đúng như kết quả mong đợi | Pass |
| U005-BB-10 | new_canceled: P2 (slot thuộc event khác) | Slot id 77 thuộc event F | event=E, new_talks=[{'id':77,'submission_code':None}] | Đặc tả hợp lý: bỏ qua slot không thuộc E; thực tế TalkSlot không lọc theo event nên slot 77 được thêm [NGHI LỖI: TalkSlot.objects.filter(id__in=...) không giới hạn event] | XFAIL (NGHI LỖI: TalkSlot.objects.filter(id__in=...) không giới hạn event) | XFAIL |
