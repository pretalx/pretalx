# Kiểm thử Hộp đen hợp nhất — V2-068 (`get_line_parts`)

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Any(start/end) | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | số cờ True: 1, 2, 3, 4 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Run1 & (start2 or end2), Run2 & (start1 or end1), Run1 or run2 (không start/end), Không gì cả.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Run1 & (start2 or end2) | P1: True → '├' | — |
| Run2 & (start1 or end1) | P1: True → '┤' | — |
| Any(start/end) | P1: có ít nhất 1 start/end → get_separator(end2,start2,start1,end1) | — |
| Run1 or run2 (không start/end) | P1: True → UD '│' | — |
| Không gì cả | P1: fill_char ('-' hoặc ' ') | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U101-BB-01` | Phân hoạch | run1 & (start2 or end2): P1 | - | start2=talk, run1=talk, các tham số khác None, fill_char='-' | Trả về ['├'] | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-02` | Phân hoạch | run2 & (start1 or end1): P1 | - | end1=talk, run2=talk, các tham số khác None, fill_char='-' | Trả về ['┤'] | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-03` | Phân hoạch | any(start/end): P1 | - | start2=talk, start1=talk, run1=run2=None, end1=end2=None, fill_char='-' | Trả về ['┬'] (get_separator(False,True,True,False)) | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-04` | Phân hoạch | run1 or run2 (không start/end): P1 | - | run1=talk, các tham số khác None, fill_char='-' | Trả về ['│'] | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-05` | Phân hoạch | không gì cả: P1 | - | tất cả None, fill_char=' ' | Trả về [' '] | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-06` | Biên | any(start/end): P1 (biên số cờ True=1) | - | start1=talk, các khác None | Trả về ['┐'] (get_separator(False,False,True,False)) | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-07` | Biên | any(start/end): P1 (biên số cờ True=4) | - | end2=start2=start1=end1=talk, run1=run2=None | Trả về ['┼'] (tổng cờ >=3) | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-08` | Cận biên | any(start/end): P1 (cận biên số cờ True=2) | - | end2=talk, end1=talk, các khác None | Trả về ['┴'] | Đúng như kết quả mong đợi | **Pass** |
| `U101-BB-09` | Cận biên | any(start/end): P1 (cận biên số cờ True=3) | - | end2=start2=start1=talk, end1=None, run1=run2=None | Trả về ['┼'] | Đúng như kết quả mong đợi | **Pass** |
