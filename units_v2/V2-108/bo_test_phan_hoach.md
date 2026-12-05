# U158 · `datetimerange` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/datetimerange.py` (dòng 49–74)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U158_datetimerange.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `cùng ngày (theo timezone hiện hành)`, `start / end có giá trị`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`cùng ngày (theo timezone hiện hành)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| start / end có giá trị | P1: cả hai có; P2: start có, end None → chỉ start; P3: cả hai None → '' | P4: start None, end có | không có biên số – chỉ phân hoạch |
| cùng ngày (theo timezone hiện hành) | P1: cùng ngày → định dạng ngắn '–'; P2: khác ngày → ' – ' | - | end = start-ngày 23:59:59 (cùng ngày) / 00:00:00 ngày kế (khác ngày) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U158-BB-01 | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P1 | activate timezone 'Europe/Berlin' | start=2025-05-01 08:00 UTC, end=2025-05-01 10:00 UTC | '<span class="timerange-block">{SHORT_DATE} {time 10:00}–{time 12:00}</span>' (separator '–' không khoảng trắng) | Đúng như kết quả mong đợi | Pass |
| U158-BB-02 | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P2 | activate 'Europe/Berlin' (UTC+2) | start=2025-05-01 20:00 UTC, end=2025-05-01 22:30 UTC | Ngày local khác (01/05 22:00 và 02/05 00:30) → dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | Pass |
| U158-BB-03 | start / end có giá trị: P2 | timezone UTC | start=2025-05-01 10:00 UTC, end=None | Trả về render_time(start,'SHORT_DATETIME_FORMAT') (thẻ <time> chứa ngày giờ ngắn) | Đúng như kết quả mong đợi | Pass |
| U158-BB-04 | start / end có giá trị: P3 | - | datetimerange(None, None) | Trả về '' | Đúng như kết quả mong đợi | Pass |
| U158-BB-05 | start / end có giá trị: P4 | - | start=None, end=2025-05-01 10:00 | Mong đợi chỉ hiển thị end hoặc ''; thực tế ném AttributeError ('NoneType' object has no attribute 'astimezone') [NGHI LỖI: không xử lý start None] | XFAIL (NGHI LỖI: datetimerange không xử lý start=None) | XFAIL |
