# Kiểm thử Hộp đen hợp nhất — V2-068 (`get_line_parts`)

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm chỉ có các biến trạng thái rời rạc (có slot / `None` và ký tự lấp đầy), không có biến mang biên số.

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Không có biến mang biên số | — | — | Chỉ áp dụng phân hoạch ở Mục 2 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào**. Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bài bắt đầu phòng trái (start1) | P1: có slot (khác None); P2: None | — |
| Bài bắt đầu phòng phải (start2) | P1: có slot (khác None); P2: None | — |
| Bài kết thúc phòng trái (end1) | P1: có slot (khác None); P2: None | — |
| Bài kết thúc phòng phải (end2) | P1: có slot (khác None); P2: None | — |
| Bài đang chạy phòng trái (run1) | P1: có slot (khác None); P2: None | — |
| Bài đang chạy phòng phải (run2) | P1: có slot (khác None); P2: None | — |
| Ký tự lấp đầy (fill_char) | P1: '-' (gạch ngang); P2: ' ' (khoảng trắng) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-068-BB-01` | Phân hoạch | run1: P1; start2: P1 (ưu tiên nhánh '├') | - | start2='t', run1='t', các tham số khác None, fill_char='-' | Trả về ['├'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-02` | Phân hoạch | run2: P1; end1: P1 (ưu tiên nhánh '┤') | - | end1='t', run2='t', các tham số khác None, fill_char='-' | Trả về ['┤'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-03` | Phân hoạch | start1: P1; start2: P1; run1 và run2: P2 | - | start1='t', start2='t', các tham số khác None, fill_char='-' | Trả về ['┬'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-04` | Phân hoạch | run1: P1; start1/start2/end1/end2: P2 | - | run1='t', các tham số khác None, fill_char='-' | Trả về ['│'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-05` | Phân hoạch | start1..run2: P2; fill_char: P2 | - | tất cả None, fill_char=' ' | Trả về [' '] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-06` | Phân hoạch | start1: P1; các tham số khác: P2 | - | start1='t', các tham số khác None, fill_char='-' | Trả về ['┐'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-07` | Phân hoạch | start1/start2/end1/end2: P1; run1/run2: P2 | - | start1='t', start2='t', end1='t', end2='t', run1=run2=None, fill_char='-' | Trả về ['┼'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-08` | Phân hoạch | end1: P1; end2: P1; các tham số khác: P2 | - | end1='t', end2='t', các tham số khác None, fill_char='-' | Trả về ['┴'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-068-BB-09` | Phân hoạch | start1/start2/end2: P1; end1/run1/run2: P2 | - | start1='t', start2='t', end2='t', end1=run1=run2=None, fill_char='-' | Trả về ['┼'] | Đúng như kết quả mong đợi | **Pass** |
