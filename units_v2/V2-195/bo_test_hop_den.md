# Bộ kiểm thử Hộp đen hợp nhất — V2-195 (`ReviewCountFilter.filter`)

- **File nguồn:** `src/pretalx/submission/interfaces/filters.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_195_ReviewCountFilter_filter.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `value (unpack low/high)` — Kiểu/bước: `domain / object (phân hoạch)`, `nom`: `giá trị hợp lệ mặc định (xem Precondition)`, Biên & cận biên: xem low và high.
  - `low (phần tử 1 của value)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: 0 (biên), 1 (cận biên trên).
  - `high (phần tử 2 của value so với self.max_count)` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: 0, max_count - 1, max_count, max_count + 1.
  - ``value` (unpack `low, high`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: xem `low` và `high`.
  - ``low` (phần tử 1 của `value`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `0` (biên), `1` (cận biên trên).
  - ``high` (phần tử 2 của `value`, so với `self.max_count`)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `0`, `max_count - 1`, `max_count`, `max_count + 1`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `value (unpack low/high)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: tuple 2 phần tử (low, high) | P2: không phải iterable (VD None → TypeError); P3: độ dài != 2 (VD (1,) → ValueError) | xem low và high |
| `low (phần tử 1 của value)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: low > 0 (truthy → lọc review_count__gte=low); P2: low == 0 hoặc None (falsy → không lọc cận dưới) | không có | 0 (biên), 1 (cận biên trên) |
| `high (phần tử 2 của value so với self.max_count)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: high is not None và high < self.max_count (lọc review_count__lte=high); P2: high is None; P3: high >= self.max_count (không lọc cận trên) | không có | 0, max_count - 1, max_count, max_count + 1 |
| ``value` (unpack `low, high`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | xem `low` và `high` |
| ``low` (phần tử 1 của `value`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `0` (biên), `1` (cận biên trên) |
| ``high` (phần tử 2 của `value`, so với `self.max_count`)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `0`, `max_count - 1`, `max_count`, `max_count + 1` |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-195-BB-01` | Phân hoạch | value: P1; low: P1; high: P1 | self.max_count = 10, stub qs | filter(qs, (2, 7)) | Gọi qs.filter(review_count__gte=2) rồi .filter(review_count__lte=7) và trả về qs kết quả | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-02` | Phân hoạch | value: P1; low: P1; high: P2 | self.max_count = 10, stub qs | filter(qs, (3, None)) | Chỉ gọi qs.filter(review_count__gte=3) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-03` | Phân hoạch | value: P1; low: P2; high: P1 | self.max_count = 10, stub qs | filter(qs, (None, 5)) | Chỉ gọi qs.filter(review_count__lte=5) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-04` | Phân hoạch | value: P1; low: P2; high: P3 | self.max_count = 10, stub qs | filter(qs, (0, 15)) | Không gọi qs.filter(...), trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-05` | Phân hoạch | value: P2 | self.max_count = 10, stub qs | filter(qs, None) | Phát sinh TypeError khi unpack value | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-06` | Phân hoạch | value: P3 | self.max_count = 10, stub qs | filter(qs, (1,)) | Phát sinh ValueError khi unpack value | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-07` | Biên | low = 0 (biên falsy của low) | self.max_count = 10, stub qs | filter(qs, (0, None)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-08` | Cận biên | low = 1 (0 + 1, cận biên truthy của low) | self.max_count = 10, stub qs | filter(qs, (1, None)) | Gọi qs.filter(review_count__gte=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-09` | Biên | high = 0 (biên dưới hợp lệ, 0 < max_count) | self.max_count = 10, stub qs | filter(qs, (None, 0)) | Gọi qs.filter(review_count__lte=0) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-10` | Cận biên | high = 9 (max_count - 1) | self.max_count = 10, stub qs | filter(qs, (None, 9)) | Gọi qs.filter(review_count__lte=9) | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-11` | Biên | high = 10 (max_count) | self.max_count = 10, stub qs | filter(qs, (None, 10)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
| `V2-195-BB-12` | Cận biên | high = 11 (max_count + 1) | self.max_count = 10, stub qs | filter(qs, (None, 11)) | Không gọi qs.filter, trả về nguyên qs | Đúng như kết quả mong đợi | **Pass** |
