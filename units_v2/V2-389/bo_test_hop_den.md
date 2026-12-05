# Kiểm thử Hộp đen hợp nhất — V2-389 (`ReviewPhase.clean`)

- **File nguồn:** `src/pretalx/submission/models/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_389_ReviewPhase_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.start | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | `start == end`, `end = start - 1s`, `end = start + 1s` |
| Self.end | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | `end == start`, `end = start - 1s`, `end = start + 1s` |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.start | P1: None; P2: datetime với start <= end (hoặc end is None) | P3: datetime với start > end (khi end khác None) |
| Self.end | P1: None; P2: datetime với end >= start (hoặc start is None) | P3: datetime với end < start (khi start khác None) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-389-BB-01` | Phân hoạch | start: P1; end: P1 | super().clean được stub | start=None, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-02` | Phân hoạch | start: P2; end: P1 | super().clean được stub | start=2026-06-01 12:00:00, end=None | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-03` | Phân hoạch | start: P1; end: P2 | super().clean được stub | start=None, end=2026-06-02 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-04` | Phân hoạch | start: P2; end: P2 | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-05 12:00:00 | Không lỗi, trả về None, gọi super().clean() | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-05` | Phân hoạch | start: P3; end: P3 | super().clean được stub | start=2026-06-05 12:00:00, end=2026-06-01 12:00:00 | ValidationError tại trường "end" với thông báo "The end of a phase has to be after its start." | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-06` | Biên | end == start (2026-06-01 12:00:00) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 12:00:00 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-07` | Cận biên | end = start - 1 giây (2026-06-01 11:59:59) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 11:59:59 | ValidationError tại trường "end" | Đúng như kết quả mong đợi | **Pass** |
| `V2-389-BB-08` | Cận biên | end = start + 1 giây (2026-06-01 12:00:01) | super().clean được stub | start=2026-06-01 12:00:00, end=2026-06-01 12:00:01 | Không lỗi, trả về None | Đúng như kết quả mong đợi | **Pass** |
