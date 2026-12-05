# Bộ kiểm thử Hộp đen hợp nhất — V2-245 (`HtmlDateTimeInput.format_value`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_245_HtmlDateTimeInput_format_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: mốc chuyển ngày/năm (`YYYY-MM-DD HH:MM:SS`, bước `±1 giây`): `2025-12-31 23:59:59`, `2026-01-01 00:00:00`, `2026-01-01 00:00:01`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dt.datetime → định dạng "YYYY-MM-DDTHH:MM"; P2: dt.date (không phải datetime) → trả về nguyên value; P3: str → trả về nguyên chuỗi; P4: None hoặc "" (falsy) → trả về nguyên value | không có | mốc chuyển ngày/năm (`YYYY-MM-DD HH:MM:SS`, bước `±1 giây`): `2025-12-31 23:59:59`, `2026-01-01 00:00:00`, `2026-01-01 00:00:01` |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-245-BB-01` | Phân hoạch | value: P1 (dt.datetime) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 5, 9, 14, 5, 30)) | "2025-05-09T14:05" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-02` | Phân hoạch | value: P2 (dt.date) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 5, 9)) | dt.date(2025, 5, 9) (trả về nguyên đối tượng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-03` | Phân hoạch | value: P3 (str) | Khởi tạo đối tượng self giả | format_value("2025-05-09T14:05") | "2025-05-09T14:05" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-04` | Phân hoạch | value: P4 (None) | Khởi tạo đối tượng self giả | format_value(None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-05` | Phân hoạch | value: P4 ("") | Khởi tạo đối tượng self giả | format_value("") | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-06` | Cận biên | value: 2025-12-31 23:59:59 (trước giao thừa -1 giây) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 12, 31, 23, 59, 59)) | "2025-12-31T23:59" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-07` | Biên | value: 2026-01-01 00:00:00 (đầu ngày/năm mới) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2026, 1, 1, 0, 0, 0)) | "2026-01-01T00:00" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-08` | Cận biên | value: 2026-01-01 00:00:01 (sau giao thừa +1 giây) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2026, 1, 1, 0, 0, 1)) | "2026-01-01T00:00" | Đúng như kết quả mong đợi | **Pass** |
