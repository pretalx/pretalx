# Bộ kiểm thử Hộp đen hợp nhất — V2-244 (`HtmlDateInput.format_value`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_244_HtmlDateInput_format_value.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: ngày chuyển năm/năm nhuận (`YYYY-MM-DD`, bước `±1 ngày`): `2024-02-28`, `2024-02-29`, `2024-03-01`, `2024-12-31`, `2025-01-01`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dt.date → định dạng "YYYY-MM-DD"; P2: dt.datetime → định dạng "YYYY-MM-DD"; P3: str → trả về nguyên chuỗi; P4: None hoặc "" (falsy) → trả về nguyên value; P5: kiểu khác (vd: int) → trả về nguyên value | không có | ngày chuyển năm/năm nhuận (`YYYY-MM-DD`, bước `±1 ngày`): `2024-02-28`, `2024-02-29`, `2024-03-01`, `2024-12-31`, `2025-01-01` |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-244-BB-01` | Phân hoạch | value: P1 (dt.date) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 5, 9)) | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-02` | Phân hoạch | value: P2 (dt.datetime) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 5, 9, 14, 30, 0)) | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-03` | Phân hoạch | value: P3 (str) | Khởi tạo đối tượng self giả | format_value("2025-05-09") | "2025-05-09" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-04` | Phân hoạch | value: P4 (None) | Khởi tạo đối tượng self giả | format_value(None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-05` | Phân hoạch | value: P4 ("") | Khởi tạo đối tượng self giả | format_value("") | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-06` | Phân hoạch | value: P5 (int) | Khởi tạo đối tượng self giả | format_value(12345) | 12345 | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-07` | Cận biên | value: 2024-02-28 (trước ngày nhuận -1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 2, 28)) | "2024-02-28" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-08` | Biên | value: 2024-02-29 (ngày nhuận cuối tháng 2) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 2, 29)) | "2024-02-29" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-09` | Cận biên | value: 2024-03-01 (sau ngày nhuận +1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 3, 1)) | "2024-03-01" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-10` | Biên | value: 2024-12-31 (ngày cuối năm) | Khởi tạo đối tượng self giả | format_value(dt.date(2024, 12, 31)) | "2024-12-31" | Đúng như kết quả mong đợi | **Pass** |
| `V2-244-BB-11` | Cận biên | value: 2025-01-01 (ngày đầu năm +1 ngày) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 1, 1)) | "2025-01-01" | Đúng như kết quả mong đợi | **Pass** |
