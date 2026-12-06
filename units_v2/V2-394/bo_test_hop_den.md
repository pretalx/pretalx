# Kiểm thử Hộp đen hợp nhất — V2-394 (`Submission.does_accept_feedback`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_394_Submission_does_accept_feedback.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm bắt đầu (self.slot.start) | Ngày giờ (bước nhảy 1 giây) | 2026-06-01 10:00:00 | 2026-06-01 11:59:59 (now - 1 giây), 2026-06-01 12:00:00 (now), 2026-06-01 12:00:01 (now + 1 giây) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Lịch chiếu (`self.slot`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Lịch chiếu (self.slot) | P1: None (chưa xếp lịch); P2: có đối tượng lịch chiếu | — |
| Thời điểm bắt đầu (self.slot.start) | P1: None; P2: trước thời điểm hiện tại (< now); P3: từ thời điểm hiện tại trở đi (>= now) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-394-BB-01` | Phân hoạch | slot: P1 | now() = 2026-06-01 12:00:00 | slot=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-02` | Phân hoạch | slot: P2; slot.start: P1 | now() = 2026-06-01 12:00:00 | slot.start=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-03` | Phân hoạch | slot: P2; slot.start: P2 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 10:00:00 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-04` | Phân hoạch | slot: P2; slot.start: P3 | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 14:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-05` | Biên | slot.start == now() (2026-06-01 12:00:00) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:00 | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-06` | Cận biên | slot.start = now() - 1 giây (2026-06-01 11:59:59) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 11:59:59 | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-394-BB-07` | Cận biên | slot.start = now() + 1 giây (2026-06-01 12:00:01) | now() = 2026-06-01 12:00:00 | slot.start=2026-06-01 12:00:01 | False | Đúng như kết quả mong đợi | **Pass** |
