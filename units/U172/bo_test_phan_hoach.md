# U172 · `TalkList.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 311–338)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U172_TalkList_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.body | B1: JSON object hợp lệ | B2: không phải JSON | không có biên số – chỉ phân hoạch |
| data['start'] | S1: ISO datetime hợp lệ; S2: thiếu/rỗng → event.datetime_from | S3: chuỗi không phải ISO | không có biên số – chỉ phân hoạch |
| data['end'] | E1: ISO hợp lệ; E2: thiếu → None | E3: không phải ISO | không có biên số – chỉ phân hoạch |
| data['duration'] | D1: chuỗi/số nguyên >0; D2: thiếu/0/'' → None | D3: không parse được int ('abc') | 0, 1, 30 (nom) |
| data['room'] | R1: pk room visible của event; R2: dict {'id': pk} | R3: thiếu/None; R4: pk room hidden; R5: pk room event khác | không có biên số – chỉ phân hoạch |
| data['slot_type'] | T1: thiếu → 'break'; T2: 'blocker' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U172-BB-01 | request.body: B1; start: S1; end: E1; duration: D2 (thiếu); room: R1; slot_type: T1 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'start':'2026-12-10T10:00:00+01:00','end':'2026-12-10T10:30:00+01:00','room':5,'title':'Coffee'} | Tạo TalkSlot trong wip_schedule room R1 slot_type 'break', description 'Coffee'; 200 JSON serialize_break (room=5, start iso); task_update_unreleased_schedule_changes.apply_async(kwargs={'event': E.slug}) được gọi | Đúng như kết quả mong đợi | Pass |
| U172-BB-02 | request.body: B1; start: S2; end: E2; duration: D1; room: R2; slot_type: T2 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':{'id':5},'duration':30,'slot_type':'blocker'} | Slot tạo ở R1 với slot.start == E.datetime_from, end=None truyền vào create_slot, duration=30, slot_type='blocker'; 200 JSON serialize_break có slot_type 'blocker', room=5 | Đúng như kết quả mong đợi | Pass |
| U172-BB-03 | request.body: B2 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | body='abc' | Mong đợi 400. Thực tế json.loads → JSONDecodeError → 500 [NGHI LỖI] | XFAIL (NGHI LỖI: đầu vào không được validate -> ValueError/500 thay vì 400) | XFAIL |
| U172-BB-04 | start: S3 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':5,'start':'not-a-date'} | Mong đợi 400. Thực tế fromisoformat → ValueError → 500 [NGHI LỖI] | XFAIL (NGHI LỖI: đầu vào không được validate -> ValueError/500 thay vì 400) | XFAIL |
| U172-BB-05 | end: E3 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':5,'start':'2026-12-10T10:00:00+01:00','end':'xyz'} | Mong đợi 400. Thực tế dt.datetime.fromisoformat('xyz') → ValueError → 500 [NGHI LỖI: thiếu kiểm tra đầu vào end] | XFAIL (NGHI LỖI: đầu vào không được validate -> ValueError/500 thay vì 400) | XFAIL |
| U172-BB-06 | duration: D3 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'room':5,'duration':'abc'} | Mong đợi 400. Thực tế int('abc') → ValueError → 500 [NGHI LỖI: thiếu kiểm tra đầu vào duration] | XFAIL (NGHI LỖI: đầu vào không được validate -> ValueError/500 thay vì 400) | XFAIL |
| U172-BB-07 | room: R3 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList | {'start':'2026-12-10T10:00:00+01:00','duration':30} | 400 {'error': 'Room unavailable.'}; không tạo slot | Đúng như kết quả mong đợi | Pass |
| U172-BB-08 | room: R4 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList; room R2 (pk=6) hidden | {'room':6,'duration':30} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | Pass |
| U172-BB-09 | room: R5 | user orga có quyền schedule.release_schedule; event E datetime_from=2026-12-10T09:00+01:00; room R1 (pk=5, visible); POST JSON tới TalkList; room pk=9 thuộc event khác | {'room':9,'duration':30} | 400 {'error': 'Room unavailable.'} | Đúng như kết quả mong đợi | Pass |
