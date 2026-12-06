# Kiểm thử Hộp đen hợp nhất — V2-108 (`datetimerange`)

- **File nguồn:** `src/pretalx/common/templatetags/datetimerange.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Thời điểm kết thúc (end) | Ngày giờ (bước nhảy 1 giây) | 2025-05-01 12:00:00 UTC | 2025-05-01 23:59:59 UTC (biên - 1 giây, cùng ngày), 2025-05-02 00:00:00 UTC (biên sang ngày kế), 2025-05-02 00:00:01 UTC (biên + 1 giây, khác ngày) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Thời điểm bắt đầu (start), Múi giờ hiện tại (timezone).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Thời điểm bắt đầu (start) | P1: có giá trị datetime; P2: rỗng (None) khi end cũng rỗng | P3: rỗng (None) khi end có giá trị (ném AttributeError) |
| Thời điểm kết thúc (end) | P1: rỗng (None); P2: cùng ngày với start theo múi giờ hiện tại; P3: khác ngày với start theo múi giờ hiện tại | — |
| Múi giờ hiện tại (timezone) | P1: UTC; P2: múi giờ lệch (ví dụ Europe/Berlin làm đổi ngày khi quy đổi) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-108-BB-01` | Phân hoạch | start: P1; end: P2; timezone: P2 | activate timezone 'Europe/Berlin' | start=2025-05-01 08:00 UTC, end=2025-05-01 10:00 UTC | '<span class="timerange-block">{SHORT_DATE} {time 10:00}–{time 12:00}</span>' (separator '–' không khoảng trắng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-02` | Phân hoạch | start: P1; end: P3; timezone: P2 | activate 'Europe/Berlin' (UTC+2) | start=2025-05-01 20:00 UTC, end=2025-05-01 22:30 UTC | Ngày local khác (01/05 22:00 và 02/05 00:30) → dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-03` | Phân hoạch | start: P1; end: P1; timezone: P1 | timezone UTC | start=2025-05-01 10:00 UTC, end=None | Trả về render_time(start,'SHORT_DATETIME_FORMAT') (thẻ <time> chứa ngày giờ ngắn) | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-04` | Phân hoạch | start: P2; end: P1 | - | datetimerange(None, None) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-05` | Phân hoạch | start: P3; end: có giá trị | - | start=None, end=2025-05-01 10:00 | Mong đợi chỉ hiển thị end hoặc ''; thực tế ném AttributeError ('NoneType' object has no attribute 'astimezone') [NGHI LỖI: không xử lý start None] | Fail (NGHI LỖI: datetimerange không xử lý start=None) | **Fail** |
| `V2-108-BB-06` | Cận biên | end = 2025-05-01 23:59:59 (biên - 1 giây cùng ngày) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-07` | Biên | end = 2025-05-02 00:00:00 (biên sang ngày kế) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `V2-108-BB-08` | Cận biên | end = 2025-05-02 00:00:01 (biên + 1 giây khác ngày) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:01 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
