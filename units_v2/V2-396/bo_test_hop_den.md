# Bộ kiểm thử Hộp đen hợp nhất — V2-396 (`Submission.signup_places_left`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_396_Submission_signup_places_left.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.effective_signup_capacity` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `capacity = 0`, `capacity = 1`.
  - `self.confirmed_signup_count` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `count = capacity - 1`, `count = capacity`, `count = capacity + 1`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.effective_signup_capacity` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (không giới hạn); P2: int >= 0 với capacity > confirmed_signup_count; P3: int >= 0 với capacity <= confirmed_signup_count | - | `capacity = 0`, `capacity = 1` |
| `self.confirmed_signup_count` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: < capacity (còn chỗ); P2: == capacity (vừa đủ); P3: > capacity (vượt sức chứa) | - | `count = capacity - 1`, `count = capacity`, `count = capacity + 1` |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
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
