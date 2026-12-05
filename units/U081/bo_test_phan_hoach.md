# U081 · `_serialize_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 16–60)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U081_serialize_changes.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| changes['count'], ['action'] | P1: có khóa | P2: thiếu khóa (KeyError) | không có biên số – chỉ phân hoạch |
| new_talks / canceled_talks: talk.submission | P1: có submission; P2: None |  | số phần tử: 0, 1, 2 |
| moved_talks: các trường submission/old_start/new_start/old_room/new_room/new_slot | P1: có giá trị; P2: None |  | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U081-BB-01 | count: P1; new_canceled: P1; moved: P1 | Slot id=5 submission code 'ABC'; moved: submission 'ABC', old_start=2026-06-10T10:00+02:00, new_start=11:00, old_room pk 1, new_room pk 2, new_info 'Floor 2', new_slot id 9 | {'count':2,'action':'update','new_talks':[slot5],'canceled_talks':[],'moved_talks':[dict]} | {'count':2,'action':'update','new_talks':[{'id':5,'submission_code':'ABC'}],'canceled_talks':[],'moved_talks':[{'submission_code':'ABC','old_start':'2026-06-10T10:00:00+02:00','new_start':'2026-06-10T11:00:00+02:00','old_room':1,'new_room':2,'new_info':'Floor 2','new_slot_id':9}]} | Đúng như kết quả mong đợi | Pass |
| U081-BB-02 | count: P1; new_canceled: P2; moved: P2 | Slot id=7 submission None; moved dict mọi trường None trừ new_info='' | {'count':2,'action':'update','new_talks':[],'canceled_talks':[slot7],'moved_talks':[dict]} | canceled_talks == [{'id':7,'submission_code':None}]; moved_talks == [{'submission_code':None,'old_start':None,'new_start':None,'old_room':None,'new_room':None,'new_info':'','new_slot_id':None}] | Đúng như kết quả mong đợi | Pass |
| U081-BB-03 | count: P2 |  | dict thiếu khóa 'count' | KeyError('count') | Đúng như kết quả mong đợi | Pass |
