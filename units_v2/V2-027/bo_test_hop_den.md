# Bộ kiểm thử Hộp đen hợp nhất — V2-027 (`compute_signup_warnings`)

- **File nguồn:** `src/pretalx/schedule/domain/warnings.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `no_capacity_slots` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử: `0`, `1`.
  - `scheduled_slots (room_capacity, explicit_capacity, signup_count)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: room_capacity vs current_capacity: ==, +1, -1; signup_count vs room_capacity: ==, +1, -1.
  - `schedule.previous_schedule` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số submission bị loại có attendee: `0`, `1`.
  - ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `room_capacity` vs `current_capacity`: `==`, `+1`, `-1`; `signup_count` vs `room_capacity`: `==`, `+1`, `-1`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `no_capacity_slots` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng; P2: có ≥ 1 slot yêu cầu signup nhưng không có sức chứa | — | số phần tử: `0`, `1` |
| `scheduled_slots (room_capacity, explicit_capacity, signup_count)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: rỗng; P2: room_capacity <= current_capacity và signup_count <= room_capacity (không cảnh báo); P3: room_capacity > current_capacity (cảnh báo signup_room_too_large); P4: signup_count > room_capacity (cảnh báo signup_overfull); P5: explicit_capacity is None (dùng room_capacity) | — | room_capacity vs current_capacity: ==, +1, -1; signup_count vs room_capacity: ==, +1, -1 |
| `schedule.previous_schedule` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None; P2: có previous_schedule nhưng không có dropped_ids; P3: có dropped_ids nhưng không có attendee; P4: có dropped_ids và có attendee (signup_count > 0) | — | số submission bị loại có attendee: `0`, `1` |
| ``scheduled_slots` (`room_capacity`, `explicit_capacity`, `signup_count`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `room_capacity` vs `current_capacity`: `==`, `+1`, `-1`; `signup_count` vs `room_capacity`: `==`, `+1`, `-1` |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-027-BB-01` | Phân hoạch | no_capacity_slots: P1; scheduled_slots: P1; previous_schedule: P1 | Lịch trống, previous_schedule=None | compute_signup_warnings(schedule) | Cả 4 danh sách trong dict đều rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-02` | Phân hoạch | no_capacity_slots: P2; scheduled_slots: P1; previous_schedule: P1 | 1 slot yêu cầu signup không có capacity | compute_signup_warnings(schedule) | signup_no_capacity có 1 phần tử; 3 khóa khác rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-03` | Phân hoạch | scheduled_slots: P3 (room_capacity > explicit_capacity) | room_capacity=50, explicit_capacity=30, signup_count=20 | compute_signup_warnings(schedule) | signup_room_too_large có 1 phần tử (room_capacity=50, current_capacity=30); signup_overfull rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-04` | Phân hoạch | scheduled_slots: P4 & P5 (explicit_capacity=None, signup_count > room_capacity) | room_capacity=20, explicit_capacity=None, signup_count=25 | compute_signup_warnings(schedule) | signup_room_too_large rỗng; signup_overfull có 1 phần tử (signup_count=25) | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-05` | Phân hoạch | previous_schedule: P2 (không có dropped_ids) | previous_ids={1}, current_ids={1, 2} | compute_signup_warnings(schedule) | signup_dropped_with_attendees rỗng | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-06` | Phân hoạch | previous_schedule: P4 (có dropped_ids và có attendee) | previous_ids={1, 2}, current_ids={2}, sub 1 có signup_count=4 | compute_signup_warnings(schedule) | signup_dropped_with_attendees có 1 phần tử {'submission': sub1, 'signup_count': 4} | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-07` | Cận biên | room_capacity = current_capacity - 1 (29 < 30) | room_capacity=29, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | signup_room_too_large == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-08` | Biên | room_capacity = current_capacity (30 == 30) | room_capacity=30, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | signup_room_too_large == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-09` | Cận biên | room_capacity = current_capacity + 1 (31 > 30) | room_capacity=31, explicit_capacity=30, signup_count=0 | compute_signup_warnings(schedule) | len(signup_room_too_large) == 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-10` | Cận biên | signup_count = room_capacity - 1 (29 < 30) | room_capacity=30, explicit_capacity=None, signup_count=29 | compute_signup_warnings(schedule) | signup_overfull == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-11` | Biên | signup_count = room_capacity (30 == 30) | room_capacity=30, explicit_capacity=None, signup_count=30 | compute_signup_warnings(schedule) | signup_overfull == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-027-BB-12` | Cận biên | signup_count = room_capacity + 1 (31 > 30) | room_capacity=30, explicit_capacity=None, signup_count=31 | compute_signup_warnings(schedule) | len(signup_overfull) == 1 | Đúng như kết quả mong đợi | **Pass** |
