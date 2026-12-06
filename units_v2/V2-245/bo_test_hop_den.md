# Kiểm thử Hộp đen hợp nhất — V2-245 (`HtmlDateTimeInput.format_value`)

- **File nguồn:** `src/pretalx/common/forms/widgets.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_245_HtmlDateTimeInput_format_value.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Giá trị ngày giờ đầu vào (value) | Ngày giờ (bước nhảy 1 giây) | 2025-05-09 14:05:30 | 2025-12-31 23:59:59 (-1 giây), 2026-01-01 00:00:00 (giao thừa), 2026-01-01 00:00:01 (+1 giây) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Giá trị ngày giờ đầu vào (value) | P1: đối tượng ngày giờ (dt.datetime) → định dạng "YYYY-MM-DDTHH:MM"; P2: đối tượng ngày (dt.date, không phải datetime) → trả về nguyên value; P3: chuỗi → trả về nguyên chuỗi; P4: None hoặc chuỗi rỗng "" → trả về nguyên value | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-245-BB-01` | Phân hoạch | value: P1 (dt.datetime) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 5, 9, 14, 5, 30)) | "2025-05-09T14:05" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-02` | Phân hoạch | value: P2 (dt.date) | Khởi tạo đối tượng self giả | format_value(dt.date(2025, 5, 9)) | dt.date(2025, 5, 9) (trả về nguyên đối tượng) | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-03` | Phân hoạch | value: P3 (str) | Khởi tạo đối tượng self giả | format_value("2025-05-09T14:05") | "2025-05-09T14:05" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-04` | Phân hoạch | value: P4 (None) | Khởi tạo đối tượng self giả | format_value(None) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-05` | Phân hoạch | value: P4 ("") | Khởi tạo đối tượng self giả | format_value("") | "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-06` | Cận biên | value: 2025-12-31 23:59:59 (trước giao thừa -1 giây) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2025, 12, 31, 23, 59, 59)) | "2025-12-31T23:59" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-07` | Biên | value: 2026-01-01 00:00:00 (đầu ngày/năm mới) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2026, 1, 1, 0, 0, 0)) | "2026-01-01T00:00" | Đúng như kết quả mong đợi | **Pass** |
| `V2-245-BB-08` | Cận biên | value: 2026-01-01 00:00:01 (sau giao thừa +1 giây) | Khởi tạo đối tượng self giả | format_value(dt.datetime(2026, 1, 1, 0, 0, 1)) | "2026-01-01T00:00" | Đúng như kết quả mong đợi | **Pass** |
