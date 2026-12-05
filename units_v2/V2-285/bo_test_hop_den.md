# Bộ kiểm thử Hộp đen hợp nhất — V2-285 (`LargeResultSetPage.end_index`)

- **File nguồn:** `src/pretalx/common/views/pagination.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_285_LargeResultSetPage_end_index.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.object_list` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(self.object_list)`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1).
  - `self.start_index()` — Kiểu/bước: `datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `start_index()`: 1 (biên dưới trang 1), 2 (cận biên).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.object_list` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng (len == 0) → trả về 0; P2: không rỗng (len >= 1) → trả về start_index() + len(object_list) - 1 | không có | `len(self.object_list)`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) |
| `self.start_index()` | datetime (YYYY-MM-DD HH:MM:SS) (ε = 1 giây) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: trang đầu (start_index() == 1); P2: trang sau (start_index() > 1) | không có | `start_index()`: 1 (biên dưới trang 1), 2 (cận biên) |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-285-BB-01` | Phân hoạch | object_list: P1 (len == 0) | self.object_list = [], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-02` | Phân hoạch | object_list: P2; start_index: P1 | self.object_list = ['a', 'b', 'c'], self.start_index = lambda: 1 | LargeResultSetPage.end_index(page) | Trả về 3 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-03` | Phân hoạch | object_list: P2; start_index: P2 | self.object_list = ['x', 'y'], self.start_index = lambda: 11 | LargeResultSetPage.end_index(page) | Trả về 12 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-04` | Biên | len(self.object_list) == 0 (min, P1) | start_index() = 1 | object_list = [] | Trả về 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-05` | Cận biên | len(self.object_list) == 1 (min+1, P2), start_index() == 1 (biên dưới) | start_index() = 1 | object_list = ['item1'] | Trả về 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-06` | Cận biên | len(self.object_list) == 1 (min+1, P2), start_index() == 2 (min+1) | start_index() = 2 | object_list = ['item1'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |
| `V2-285-BB-07` | Cận biên | len(self.object_list) == 2 (min+2, P2), start_index() == 1 | start_index() = 1 | object_list = ['item1', 'item2'] | Trả về 2 | Đúng như kết quả mong đợi | **Pass** |
