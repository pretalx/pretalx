# Kiểm thử Hộp đen hợp nhất — V2-108 (`datetimerange`)

- **File nguồn:** `src/pretalx/common/templatetags/datetimerange.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Cùng ngày (theo timezone hiện hành) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | end = start-ngày 23:59:59 (cùng ngày) / 00:00:00 ngày kế (khác ngày) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Start / end có giá trị.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Start / end có giá trị | P1: cả hai có; P2: start có, end None → chỉ start; P3: cả hai None → '' | P4: start None, end có |
| Cùng ngày (theo timezone hiện hành) | P1: cùng ngày → định dạng ngắn '–'; P2: khác ngày → ' – ' | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U158-BB-01` | Phân hoạch | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P1 | activate timezone 'Europe/Berlin' | start=2025-05-01 08:00 UTC, end=2025-05-01 10:00 UTC | '<span class="timerange-block">{SHORT_DATE} {time 10:00}–{time 12:00}</span>' (separator '–' không khoảng trắng) | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-02` | Phân hoạch | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P2 | activate 'Europe/Berlin' (UTC+2) | start=2025-05-01 20:00 UTC, end=2025-05-01 22:30 UTC | Ngày local khác (01/05 22:00 và 02/05 00:30) → dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-03` | Phân hoạch | start / end có giá trị: P2 | timezone UTC | start=2025-05-01 10:00 UTC, end=None | Trả về render_time(start,'SHORT_DATETIME_FORMAT') (thẻ <time> chứa ngày giờ ngắn) | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-04` | Phân hoạch | start / end có giá trị: P3 | - | datetimerange(None, None) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-05` | Phân hoạch | start / end có giá trị: P4 | - | start=None, end=2025-05-01 10:00 | Mong đợi chỉ hiển thị end hoặc ''; thực tế ném AttributeError ('NoneType' object has no attribute 'astimezone') [NGHI LỖI: không xử lý start None] | XFAIL (NGHI LỖI: datetimerange không xử lý start=None) | **XFAIL** |
| `U158-BB-06` | Biên | cùng ngày (theo timezone hiện hành): end = 23:59:59 cùng ngày (P1) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-07` | Cận biên | cùng ngày (theo timezone hiện hành): end = 00:00:00 ngày kế (P2) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
