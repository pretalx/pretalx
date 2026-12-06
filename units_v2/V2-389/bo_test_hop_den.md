# Kiểm thử Hộp đen hợp nhất — V2-389 (`ReviewPhase.clean`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm bắt đầu (`self.start`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-01 12:00:00 UTC` | so với `self.end = 2026-06-05 12:00:00 UTC`: `2026-06-05 11:59:59 UTC` (`B - 1 giây`), `2026-06-05 12:00:00 UTC` (`B`), `2026-06-05 12:00:01 UTC` (`B + 1 giây`) |
| Thời điểm kết thúc (`self.end`) | Ngày giờ (bước nhảy 1 giây) | `2026-06-05 12:00:00 UTC` | so với `self.start = 2026-06-01 12:00:00 UTC`: `2026-06-01 11:59:59 UTC` (`B - 1 giây`), `2026-06-01 12:00:00 UTC` (`B`), `2026-06-01 12:00:01 UTC` (`B + 1 giây`) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm bắt đầu (`self.start`) | P1: `None`; P2: ngày giờ với `start <= end` (hoặc `end is None`) | I1: ngày giờ với `start > end` (khi `end` khác `None`) |
| Thời điểm kết thúc (`self.end`) | P1: `None`; P2: ngày giờ với `end >= start` (hoặc `start is None`) | I1: ngày giờ với `end < start` (khi `start` khác `None`) |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-389-BB-01` | Phân hoạch | self.start: P1; self.end: P1 | super().clean được stub | start=None, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-02` | Phân hoạch | self.start: P2; self.end: P1 | super().clean được stub | start=2026-06-01 12:00:00, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-03` | Phân hoạch | self.start: P1; self.end: P2 | super().clean được stub | start=None, end=2026-06-02 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-04` | Phân hoạch | self.start: P2; self.end: P2 | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-05` | Phân hoạch | self.start: I1; self.end: I1 | super().clean được stub | start=2026-06-05 12:00:00, end=2026-06-01 12:00:00 | ValidationError tại trường "end" với thông báo "The end of a phase has to be after its start." | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-06` | Biên | self.end = B (2026-06-01 12:00:00 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-07` | Cận biên | self.end = B - 1 giây (2026-06-01 11:59:59 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 11:59:59 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-08` | Cận biên | self.end = B + 1 giây (2026-06-01 12:00:01 UTC) | super().clean được stub; self.start = 2026-06-01 12:00:00 UTC | start=2026-06-01 12:00:00, end=2026-06-01 12:00:01 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-09` | Cận biên | self.start = B - 1 giây (2026-06-05 11:59:59 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 11:59:59, end=2026-06-05 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-10` | Biên | self.start = B (2026-06-05 12:00:00 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-11` | Cận biên | self.start = B + 1 giây (2026-06-05 12:00:01 UTC) | super().clean được stub; self.end = 2026-06-05 12:00:00 UTC | start=2026-06-05 12:00:01, end=2026-06-05 12:00:00 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |
