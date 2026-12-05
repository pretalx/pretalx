# Bộ kiểm thử Hộp đen hợp nhất — V2-098 (`Submission.signup_status`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_098_Submission_signup_status.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.effective_signup_capacity` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `capacity = 0` và `capacity = 10`.
  - `self.confirmed_signup_count` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: với `capacity = 10`: `9` (`capacity-1`), `10` (`capacity`), `11` (`capacity+1`); với `capacity = 0`: `0`, `1`.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._annotated_signup_status`, `self.event.get_feature_flag("attendee_signup")`, `self.requires_signup`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self._annotated_signup_status` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có thuộc tính _annotated_signup_status (trả về trực tiếp, kể cả None); P2: không có thuộc tính | — | Không có biên số – chỉ phân hoạch |
| `self.event.get_feature_flag("attendee_signup")` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: True; P2: False → None | — | Không có biên số – chỉ phân hoạch |
| `self.requires_signup` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: True; P2: False → None | — | Không có biên số – chỉ phân hoạch |
| `self.effective_signup_capacity` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (không giới hạn → OPEN); P2: số nguyên >= 0 | — | `capacity = 0` và `capacity = 10` |
| `self.confirmed_signup_count` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: < capacity → OPEN; P2: >= capacity → FULL | — | với `capacity = 10`: `9` (`capacity-1`), `10` (`capacity`), `11` (`capacity+1`); với `capacity = 0`: `0`, `1` |

## 3. Bảng Test Case Hộp đen hợp nhất (12 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-098-BB-01` | Phân hoạch | _annotated_signup_status: P1 (có giá trị FULL) | self._annotated_signup_status=SignupStatus.FULL | Submission.signup_status.func(self) | SignupStatus.FULL, không gọi get_feature_flag | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-02` | Phân hoạch | _annotated_signup_status: P1 (có giá trị None) | self._annotated_signup_status=None | Submission.signup_status.func(self) | None, không gọi get_feature_flag | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-03` | Phân hoạch | _annotated_signup_status: P2; attendee_signup: P2 (False) | get_feature_flag("attendee_signup")=False | Submission.signup_status.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-04` | Phân hoạch | _annotated_signup_status: P2; attendee_signup: P1; requires_signup: P2 (False) | attendee_signup=True, requires_signup=False | Submission.signup_status.func(self) | None | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-05` | Phân hoạch | attendee_signup: P1; requires_signup: P1; capacity: P1 (None) | effective_signup_capacity=None, confirmed_signup_count=50 | Submission.signup_status.func(self) | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-06` | Phân hoạch | capacity: P2 (20); confirmed_signup_count: P1 (5 < 20) | effective_signup_capacity=20, confirmed_signup_count=5 | Submission.signup_status.func(self) | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-07` | Phân hoạch | capacity: P2 (20); confirmed_signup_count: P2 (25 >= 20) | effective_signup_capacity=20, confirmed_signup_count=25 | Submission.signup_status.func(self) | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-08` | Cận biên | confirmed_signup_count == capacity - 1 (9, capacity=10, P1) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=9 | SignupStatus.OPEN | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-09` | Biên | confirmed_signup_count == capacity (10, capacity=10, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=10 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-10` | Cận biên | confirmed_signup_count == capacity + 1 (11, capacity=10, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=10 | confirmed_signup_count=11 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-11` | Biên | capacity == 0, confirmed_signup_count == 0 (biên 0, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=0 | confirmed_signup_count=0 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
| `V2-098-BB-12` | Cận biên | capacity == 0, confirmed_signup_count == 1 (0 + 1, P2) | attendee_signup=True, requires_signup=True, effective_signup_capacity=0 | confirmed_signup_count=1 | SignupStatus.FULL | Đúng như kết quả mong đợi | **Pass** |
