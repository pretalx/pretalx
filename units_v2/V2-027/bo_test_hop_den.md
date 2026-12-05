# Kiểm thử Hộp đen hợp nhất — V2-027 (`compute_signup_warnings`)

- **File nguồn:** `src/pretalx/schedule/domain/warnings.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| No_capacity_slots | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số phần tử: `0`, `1` |
| Scheduled_slots (room_capacity, explicit_capacity, signup_count) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | room_capacity vs current_capacity: ==, +1, -1; signup_count vs room_capacity: ==, +1, -1 |
| Schedule.previous_schedule | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | số submission bị loại có attendee: `0`, `1` |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| No_capacity_slots | P1: rỗng; P2: có ≥ 1 slot yêu cầu signup nhưng không có sức chứa | — |
| Scheduled_slots (room_capacity, explicit_capacity, signup_count) | P1: rỗng; P2: room_capacity <= current_capacity và signup_count <= room_capacity (không cảnh báo); P3: room_capacity > current_capacity (cảnh báo signup_room_too_large); P4: signup_count > room_capacity (cảnh báo signup_overfull); P5: explicit_capacity is None (dùng room_capacity) | — |
| Schedule.previous_schedule | P1: None; P2: có previous_schedule nhưng không có dropped_ids; P3: có dropped_ids nhưng không có attendee; P4: có dropped_ids và có attendee (signup_count > 0) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
