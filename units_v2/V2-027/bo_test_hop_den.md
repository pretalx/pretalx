# Kiểm thử Hộp đen hợp nhất — V2-027 (`compute_signup_warnings`)

- **File nguồn:** `src/pretalx/schedule/domain/warnings.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_027_compute_signup_warnings.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số phiên yêu cầu đăng ký chưa có sức chứa | Số lượng phần tử (bước nhảy 1) | 2 phiên | 0, 1 phiên (không thể < 0) |
| Sức chứa phòng (room_capacity) | Số nguyên (bước nhảy 1) | 30 chỗ | current_capacity - 1, current_capacity, current_capacity + 1 (vd 29, 30, 31 với current_capacity = 30) |
| Số người đăng ký đã xác nhận (signup_count) | Số nguyên (bước nhảy 1) | 20 người | room_capacity - 1, room_capacity, room_capacity + 1 (vd 29, 30, 31 với room_capacity = 30) |
| Số bài bị bỏ khỏi lịch có người đăng ký | Số lượng phần tử (bước nhảy 1) | 2 bài | 0, 1 bài (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Sức chứa riêng của bài nộp (explicit_capacity), Lịch trước đó (schedule.previous_schedule).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số phiên yêu cầu đăng ký chưa có sức chứa | P1: 0 phiên; P2: có từ 1 phiên trở lên | — |
| Sức chứa phòng (room_capacity) | P1: nhỏ hơn hoặc bằng sức chứa hiệu lực (không cảnh báo); P2: lớn hơn sức chứa hiệu lực (cảnh báo phòng quá lớn) | — |
| Sức chứa riêng của bài nộp (explicit_capacity) | P1: có giá trị số nguyên; P2: None (dùng sức chứa phòng) | — |
| Số người đăng ký đã xác nhận (signup_count) | P1: nhỏ hơn hoặc bằng sức chứa phòng (không cảnh báo); P2: lớn hơn sức chứa phòng (cảnh báo quá tải) | — |
| Lịch trước đó (schedule.previous_schedule) | P1: None (không có lịch trước); P2: có lịch trước nhưng không có bài bị bỏ; P3: có lịch trước và có bài bị bỏ | — |
| Số bài bị bỏ khỏi lịch có người đăng ký | P1: 0 bài (không cảnh báo); P2: có từ 1 bài trở lên (cảnh báo bài bị bỏ có người đăng ký) | — |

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
