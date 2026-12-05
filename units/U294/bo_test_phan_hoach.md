# U294 · `RoomHide.perform_action` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 550–558)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U294_RoomHide_perform_action.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| room.is_in_use | I1: False → ẩn được | I2: True → ValidationError | không có biên số – chỉ phân hoạch |
| room.hidden ban đầu | H1: False; H2: True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U294-BB-01 | room.is_in_use: I1; room.hidden: H1 | user orga quyền schedule.update_room; room R1; R1 không có slot nào | POST hide R1 | R1.hidden=True lưu DB; log '.hide' (person=user, orga=True); message success 'The room has been hidden.'; redirect action_back_url | Đúng như kết quả mong đợi | Pass |
| U294-BB-02 | room.is_in_use: I1; room.hidden: H2 | user orga quyền schedule.update_room; room R1; R1 đã hidden, không dùng | POST hide R1 | R1.hidden vẫn True; message success; log '.hide' ghi thêm | Đúng như kết quả mong đợi | Pass |
| U294-BB-03 | room.is_in_use: I2; room.hidden: H1 | user orga quyền schedule.update_room; room R1; R1 có talk slot đang xếp lịch trong wip | POST hide R1 | R1.hidden vẫn False; message error ROOM_IN_USE_ERROR; không ghi log | Đúng như kết quả mong đợi | Pass |
