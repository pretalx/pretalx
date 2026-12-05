# U056 · `calculate_schedule_changes` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/changes.py` (dòng 166–243)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U056_calculate_schedule_changes.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| schedule.previous_schedule | P1: có | P2: None | không có biên số – chỉ phân hoạch |
| quan hệ slot cũ/mới theo (submission, room, local_start) | P1: giống hệt; P2: submission mới; P3: submission bị bỏ; P4: đổi room/giờ; P5: số slot của 1 submission tăng; P6: số slot giảm |  | số thay đổi count: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U056-BB-01 | previous: P1; relation: P3 | v1 có A@R1 10:00 và B@R1 12:00, v2 chỉ có A@R1 10:00 | calculate_schedule_changes(v2) | canceled_talks==[slot B cũ], count 1, action 'update' | Đúng như kết quả mong đợi | Pass |
| U056-BB-02 | previous: P1; relation: P4 | A@R1 10:00 → A@R2 11:00 | calculate_schedule_changes(v2) | moved_talks có 1 dict old_room R1, new_room R2, old_start 10:00, new_start 11:00, new_info=str(R2.speaker_info); count 1 | Đúng như kết quả mong đợi | Pass |
| U056-BB-03 | previous: P1; relation: P5 | A: 1 slot → 2 slot (giữ slot 10:00, thêm 14:00); flag present_multiple_times | calculate_schedule_changes(v2) | new_talks==[slot A 14:00], moved [], count 1 | Đúng như kết quả mong đợi | Pass |
| U056-BB-04 | previous: P1; relation: P6 | A: 2 slot → 1 (giữ 10:00) | calculate_schedule_changes(v2) | canceled_talks==[slot 14:00 cũ], count 1 | Đúng như kết quả mong đợi | Pass |
| U056-BB-05 | previous: P2 | Schedule đầu tiên | calculate_schedule_changes(v1) | {'count':0,'action':'create','new_talks':[],'canceled_talks':[],'moved_talks':[]} | Đúng như kết quả mong đợi | Pass |
