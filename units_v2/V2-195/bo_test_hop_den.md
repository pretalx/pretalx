# Kiểm thử Hộp đen hợp nhất — V2-195 (`ReviewCountFilter.filter`)

- **File nguồn:** `src/pretalx/submission/interfaces/filters.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_195_ReviewCountFilter_filter.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Value (unpack low/high) | Trạng thái / đối tượng (không có biên số) | mức bình thường (xem điều kiện nền) | xem low và high |
| Low (phần tử 1 của value) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | 0 (biên), 1 (cận biên trên) |
| High (phần tử 2 của value so với self.max_count) | Số lượng phần tử (bước nhảy 1) | kích thước giữa miền hợp lệ | 0, max_count - 1, max_count, max_count + 1 |
| Value (unpack low, high) | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | xem `low` và `high` |
| High (phần tử 2 của value, so với self.max_count) | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | `0`, `max_count - 1`, `max_count`, `max_count + 1` |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Value (unpack low/high) | P1: tuple 2 phần tử (low, high) | P2: không phải iterable (VD None → TypeError); P3: độ dài != 2 (VD (1,) → ValueError) |
| Low (phần tử 1 của value) | P1: low > 0 (truthy → lọc review_count__gte=low); P2: low == 0 hoặc None (falsy → không lọc cận dưới) | không có |
| High (phần tử 2 của value so với self.max_count) | P1: high is not None và high < self.max_count (lọc review_count__lte=high); P2: high is None; P3: high >= self.max_count (không lọc cận trên) | không có |
| Value (unpack low, high) | Theo điều kiện đầu vào hợp lệ | — |
| High (phần tử 2 của value, so với self.max_count) | Theo điều kiện đầu vào hợp lệ | — |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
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
