# Bộ kiểm thử Hộp đen hợp nhất — V2-108 (`datetimerange`)

- **File nguồn:** `src/pretalx/common/templatetags/datetimerange.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_108_datetimerange.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `cùng ngày (theo timezone hiện hành)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: end = start-ngày 23:59:59 (cùng ngày) / 00:00:00 ngày kế (khác ngày).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `start / end có giá trị`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `start / end có giá trị` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: cả hai có; P2: start có, end None → chỉ start; P3: cả hai None → '' | P4: start None, end có | Không có biên số – chỉ phân hoạch |
| `cùng ngày (theo timezone hiện hành)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: cùng ngày → định dạng ngắn '–'; P2: khác ngày → ' – ' | - | end = start-ngày 23:59:59 (cùng ngày) / 00:00:00 ngày kế (khác ngày) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U158-BB-01` | Phân hoạch | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P1 | activate timezone 'Europe/Berlin' | start=2025-05-01 08:00 UTC, end=2025-05-01 10:00 UTC | '<span class="timerange-block">{SHORT_DATE} {time 10:00}–{time 12:00}</span>' (separator '–' không khoảng trắng) | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-02` | Phân hoạch | start / end có giá trị: P1; cùng ngày (theo timezone hiện hành): P2 | activate 'Europe/Berlin' (UTC+2) | start=2025-05-01 20:00 UTC, end=2025-05-01 22:30 UTC | Ngày local khác (01/05 22:00 và 02/05 00:30) → dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-03` | Phân hoạch | start / end có giá trị: P2 | timezone UTC | start=2025-05-01 10:00 UTC, end=None | Trả về render_time(start,'SHORT_DATETIME_FORMAT') (thẻ <time> chứa ngày giờ ngắn) | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-04` | Phân hoạch | start / end có giá trị: P3 | - | datetimerange(None, None) | Trả về '' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-05` | Phân hoạch | start / end có giá trị: P4 | - | start=None, end=2025-05-01 10:00 | Mong đợi chỉ hiển thị end hoặc ''; thực tế ném AttributeError ('NoneType' object has no attribute 'astimezone') [NGHI LỖI: không xử lý start None] | XFAIL (NGHI LỖI: datetimerange không xử lý start=None) | **XFAIL** |
| `U158-BB-06` | Biên | cùng ngày (theo timezone hiện hành): end = 23:59:59 cùng ngày (P1) | timezone UTC | start=2025-05-01 10:00, end=2025-05-01 23:59:59 | Dùng định dạng cùng ngày, separator '–' | Đúng như kết quả mong đợi | **Pass** |
| `U158-BB-07` | Cận biên | cùng ngày (theo timezone hiện hành): end = 00:00:00 ngày kế (P2) | timezone UTC | start=2025-05-01 10:00, end=2025-05-02 00:00:00 | Dùng SHORT_DATETIME_FORMAT cho cả hai, separator ' – ' | Đúng như kết quả mong đợi | **Pass** |
