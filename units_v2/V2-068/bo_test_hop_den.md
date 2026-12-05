# Bộ kiểm thử Hộp đen hợp nhất — V2-068 (`get_line_parts`)

- **File nguồn:** `src/pretalx/agenda/views/ascii.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_068_get_line_parts.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `any(start/end)` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số cờ True: 1, 2, 3, 4.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `run1 & (start2 or end2)`, `run2 & (start1 or end1)`, `run1 or run2 (không start/end)`, `không gì cả`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `run1 & (start2 or end2)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: True → '├' | - | Không có biên số – chỉ phân hoạch |
| `run2 & (start1 or end1)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: True → '┤' | - | Không có biên số – chỉ phân hoạch |
| `any(start/end)` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có ít nhất 1 start/end → get_separator(end2,start2,start1,end1) | - | số cờ True: 1, 2, 3, 4 |
| `run1 or run2 (không start/end)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: True → UD '│' | - | Không có biên số – chỉ phân hoạch |
| `không gì cả` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: fill_char ('-' hoặc ' ') | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
