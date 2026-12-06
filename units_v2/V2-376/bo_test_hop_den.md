# Kiểm thử Hộp đen hợp nhất — V2-376 (`Schedule.previous_schedule`)

- **File nguồn:** `src/pretalx/schedule/models/schedule.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_376_Schedule_previous_schedule.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm phát hành lịch hiện tại (`self.published`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-02 12:00:00 UTC` | so với lịch khác tại `2026-06-01 12:00:00 UTC`: `2026-06-01 11:59:59 UTC` (`B - 1 giây`), `2026-06-01 12:00:00 UTC` (`B`), `2026-06-01 12:00:01 UTC` (`B + 1 giây`) |
| Thời điểm phát hành lịch khác (`other.published`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-01 12:00:00 UTC` | so với lịch hiện tại tại `2026-06-02 12:00:00 UTC`: `2026-06-02 11:59:59 UTC` (`B - 1 giây`), `2026-06-02 12:00:00 UTC` (`B`), `2026-06-02 12:00:01 UTC` (`B + 1 giây`) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm phát hành lịch hiện tại (`self.published`) | P1: `None` (lịch nháp WIP); P2: có ngày giờ phát hành | — |
| Các lịch khác của sự kiện (`other.published`) | P1: có lịch phát hành trước; P2: không có lịch phát hành trước | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-376-BB-01` | Phân hoạch | self.published: P1; others: P1 | v1 (t1), v2 (t2>t1), WIP | wip.previous_schedule | v2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-02` | Phân hoạch | self.published: P2; others: P2 | v1 là bản đầu tiên (chỉ có thêm WIP) | v1.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-03` | Biên | other.published = B (2026-06-02 12:00:00 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-04` | Cận biên | other.published = B - 1 giây (2026-06-02 11:59:59 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published - 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-05` | Cận biên | other.published = B + 1 giây (2026-06-02 12:00:01 UTC) | v2.published = 2026-06-02 12:00:00 UTC; v1.published = v2.published + 1s | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-06` | Cận biên | self.published = B - 1 giây (2026-06-01 11:59:59 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published - 1s | v2.previous_schedule | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-07` | Biên | self.published = B (2026-06-01 12:00:00 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published | v2.previous_schedule | None (published__lt nghiêm ngặt) | Đúng như kết quả mong đợi | **Pass** |
| `V2-376-BB-08` | Cận biên | self.published = B + 1 giây (2026-06-01 12:00:01 UTC) | v1.published = 2026-06-01 12:00:00 UTC; v2.published = v1.published + 1s | v2.previous_schedule | v1 | Đúng như kết quả mong đợi | **Pass** |
