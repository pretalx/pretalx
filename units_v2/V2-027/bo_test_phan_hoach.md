# V2-027 · `compute_signup_warnings` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 353–449)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_027_compute_signup_warnings.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``no_capacity_slots``, ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)`, ``schedule.previous_schedule``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``no_capacity_slots``, ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)`, ``schedule.previous_schedule``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `no_capacity_slots` | P1: rỗng; P2: có ≥ 1 slot yêu cầu signup nhưng không có sức chứa | — | số phần tử: `0`, `1` |
| `scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`) | P1: rỗng; P2: `room_capacity <= current_capacity` và `signup_count <= room_capacity` (không cảnh báo); P3: `room_capacity > current_capacity` (cảnh báo `signup_room_too_large`); P4: `signup_count > room_capacity` (cảnh báo `signup_overfull`); P5: `explicit_capacity is None` (dùng `room_capacity`) | — | `room_capacity` vs `current_capacity`: `==`, `+1`, `-1`; `signup_count` vs `room_capacity`: `==`, `+1`, `-1` |
| `schedule.previous_schedule` | P1: `None`; P2: có `previous_schedule` nhưng không có `dropped_ids`; P3: có `dropped_ids` nhưng không có attendee; P4: có `dropped_ids` và có attendee (`signup_count > 0`) | — | số submission bị loại có attendee: `0`, `1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-027-BB-01 | `no_capacity_slots`: P1; `scheduled_slots`: P1; `previous_schedule`: P1 | Lịch trống, `previous_schedule=None` | `compute_signup_warnings(schedule)` | Cả 4 danh sách trong dict đều rỗng | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-02 | `no_capacity_slots`: P2; `scheduled_slots`: P1; `previous_schedule`: P1 | 1 slot yêu cầu signup không có capacity | `compute_signup_warnings(schedule)` | `signup_no_capacity` có 1 phần tử; 3 khóa khác rỗng | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-03 | `scheduled_slots`: P3 (`room_capacity > explicit_capacity`) | `room_capacity=50`, `explicit_capacity=30`, `signup_count=20` | `compute_signup_warnings(schedule)` | `signup_room_too_large` có 1 phần tử (`room_capacity=50, current_capacity=30`); `signup_overfull` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-04 | `scheduled_slots`: P4 & P5 (`explicit_capacity=None`, `signup_count > room_capacity`) | `room_capacity=20`, `explicit_capacity=None`, `signup_count=25` | `compute_signup_warnings(schedule)` | `signup_room_too_large` rỗng; `signup_overfull` có 1 phần tử (`signup_count=25`) | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-05 | `previous_schedule`: P2 (không có `dropped_ids`) | `previous_ids={1}`, `current_ids={1, 2}` | `compute_signup_warnings(schedule)` | `signup_dropped_with_attendees` rỗng | Đúng như kết quả mong đợi | Pass |
| V2-027-BB-06 | `previous_schedule`: P4 (có `dropped_ids` và có attendee) | `previous_ids={1, 2}`, `current_ids={2}`, sub 1 có `signup_count=4` | `compute_signup_warnings(schedule)` | `signup_dropped_with_attendees` có 1 phần tử `{"submission": sub1, "signup_count": 4}` | Đúng như kết quả mong đợi | Pass |
