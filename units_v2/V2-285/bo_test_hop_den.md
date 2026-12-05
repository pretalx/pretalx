# Kiểm thử Hộp đen hợp nhất — V2-285 (`LargeResultSetPage.end_index`)

- **File nguồn:** `src/pretalx/common/views/pagination.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_285_LargeResultSetPage_end_index.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.object_list | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | `len(self.object_list)`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) |
| Self.start_index() | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | mức bình thường giữa vùng hợp lệ | `start_index()`: 1 (biên dưới trang 1), 2 (cận biên) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object_list | P1: rỗng (len == 0) → trả về 0; P2: không rỗng (len >= 1) → trả về start_index() + len(object_list) - 1 | không có |
| Self.start_index() | P1: trang đầu (start_index() == 1); P2: trang sau (start_index() > 1) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-285-BB-01` | Phân hoạch | object_list: P1 (len == 0) | self.object_list = [], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-02` | Phân hoạch | object_list: P2; start_index: P1 | self.object_list = ['a', 'b', 'c'], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-03` | Phân hoạch | object_list: P2; start_index: P2 | self.object_list = ['x', 'y'], self.start_index = lambda: 11 | LargeResultSetPage.end_index(page) | Trả về 12 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-04` | Biên | len(self.object_list) == 0 (min, P1) | start_index() = 1 | object_list = [] | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-05` | Cận biên | len(self.object_list) == 1 (min+1, P2), start_index() == 1 (biên dưới) | start_index() = 1 | object_list = ['item1'] | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-06` | Cận biên | len(self.object_list) == 1 (min+1, P2), start_index() == 2 (min+1) | start_index() = 2 | object_list = ['item1'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-07` | Cận biên | len(self.object_list) == 2 (min+2, P2), start_index() == 1 | start_index() = 1 | object_list = ['item1', 'item2'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |
