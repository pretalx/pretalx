# U145 · `_signup_capacity_warnings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 138–168)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U145_signup_capacity_warnings.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| feature flag attendee_signup | P1: bật | P2: tắt | không có biên số – chỉ phân hoạch |
| talk.room / room.capacity | P1: room có capacity>0 | P2: room None; P3: capacity None/0 | không có biên số – chỉ phân hoạch |
| _annotated_requires_signup / submission.requires_signup | P1: annotated True; P2: annotated None → dùng submission.requires_signup | P3: annotated False (bỏ qua submission) | không có biên số – chỉ phân hoạch |
| submission.attendee_signup_capacity | P1: số nguyên | P2: None | không có biên số – chỉ phân hoạch |
| room.capacity so với signup capacity | P1: room >= capacity (không cảnh báo) | P2: room < capacity (cảnh báo) | capacity=50: room 49, 50, 51 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U145-BB-01 | flag: P1; room: P1; annotated: P2; capacity: P1; so_sanh: P2 | Không có thuộc tính _annotated_requires_signup; submission.requires_signup=True; room 'Hall' capacity 10; attendee_signup_capacity 50 | _signup_capacity_warnings(talk) | 1 cảnh báo type 'signup_room_too_small' | Đúng như kết quả mong đợi | Pass |
| U145-BB-02 | flag: P1; room: P1; annotated: P1; capacity: P1; so_sanh: P1 | _annotated_requires_signup=True; room capacity 60; signup capacity 50 | _signup_capacity_warnings(talk) | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-03 | flag: P2 | Flag tắt; room 10, capacity 50, requires_signup | _signup_capacity_warnings(talk) | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-04 | room: P2 | Flag bật; talk.room=None | _signup_capacity_warnings(talk) | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-05 | room: P3 | Flag bật; room.capacity=0 | _signup_capacity_warnings(talk) | [] (0 falsy) | Đúng như kết quả mong đợi | Pass |
| U145-BB-06 | annotated: P3 | _annotated_requires_signup=False; submission.requires_signup=True; room 10 < 50 | _signup_capacity_warnings(talk) | [] | Đúng như kết quả mong đợi | Pass |
| U145-BB-07 | capacity: P2 | Flag bật; requires_signup True; room 10; attendee_signup_capacity=None | _signup_capacity_warnings(talk) | [] | Đúng như kết quả mong đợi | Pass |
