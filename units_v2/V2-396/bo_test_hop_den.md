# Kiểm thử Hộp đen hợp nhất — V2-396 (`Submission.signup_places_left`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_396_Submission_signup_places_left.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Sức chứa đăng ký (self.effective_signup_capacity) | Số nguyên (bước nhảy 1) | 10 | 0, 1 (không thể < 0) |
| Số lượt đã xác nhận (self.confirmed_signup_count) | Số nguyên (bước nhảy 1) | 5 | 0, 1 (không thể < 0); 9, 10, 11 (tại sức chứa = 10) |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Sức chứa đăng ký (self.effective_signup_capacity) | P1: None (không giới hạn); P2: số nguyên >= 0 còn chỗ (> số đã xác nhận); P3: số nguyên >= 0 hết chỗ (<= số đã xác nhận) | — |
| Số lượt đã xác nhận (self.confirmed_signup_count) | P1: từ 0 đến < sức chứa (còn chỗ); P2: bằng sức chứa (vừa đủ); P3: lớn hơn sức chứa (vượt sức chứa) | — |

## 3. Bảng Test Case Hộp đen hợp nhất (11 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-396-BB-01` | Phân hoạch | effective_signup_capacity: P1 | — | effective_signup_capacity=None, confirmed_signup_count=5 | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-02` | Phân hoạch | effective_signup_capacity: P2; confirmed_signup_count: P1 | — | effective_signup_capacity=20, confirmed_signup_count=7 | 13 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-03` | Phân hoạch | effective_signup_capacity: P3; confirmed_signup_count: P2 | — | effective_signup_capacity=10, confirmed_signup_count=10 | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-04` | Phân hoạch | effective_signup_capacity: P3; confirmed_signup_count: P3 | — | effective_signup_capacity=10, confirmed_signup_count=15 | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-05` | Biên | capacity = 0, confirmed_signup_count = 0 (biên dưới sức chứa) | — | effective_signup_capacity=0, confirmed_signup_count=0 | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-06` | Cận biên | capacity = 1, confirmed_signup_count = 0 (min + 1) | — | effective_signup_capacity=1, confirmed_signup_count=0 | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-07` | Biên | confirmed_signup_count == capacity (10) | effective_signup_capacity=10 | confirmed_signup_count=10 | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-08` | Cận biên | confirmed_signup_count = capacity - 1 (9) | effective_signup_capacity=10 | confirmed_signup_count=9 | 1 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-09` | Cận biên | confirmed_signup_count = capacity + 1 (11) | effective_signup_capacity=10 | confirmed_signup_count=11 | 0 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-10` | Biên | confirmed_signup_count = 0 (biên dưới không âm) | effective_signup_capacity=10 | confirmed_signup_count=0 | 10 | Đúng như kết quả mong đợi | **Pass** |
| `V2-396-BB-11` | Cận biên | confirmed_signup_count = 1 (0 + 1) | effective_signup_capacity=10 | confirmed_signup_count=1 | 9 | Đúng như kết quả mong đợi | **Pass** |
