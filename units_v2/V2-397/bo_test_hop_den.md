# Bộ kiểm thử Hộp đen hợp nhất — V2-397 (`is_speaker`)

- **File nguồn:** `src/pretalx/submission/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_397_is_speaker.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `obj` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử của `obj.speakers.all()`: `0`, `1`, `2` (biên vòng lặp `any(...)`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: ẩn danh (is_anonymous=True); P2: đã đăng nhập (is_anonymous=False) có pk khớp speaker; P3: đã đăng nhập (is_anonymous=False) có pk không khớp speaker nào | - | Không có biên số – chỉ phân hoạch |
| `obj` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None (hoặc obj.submission=None); P2: chưa lưu (_state.adding=True); P3: submission đã lưu (_state.adding=False); P4: đối tượng bọc có .submission đã lưu | - | số phần tử của `obj.speakers.all()`: `0`, `1`, `2` (biên vòng lặp `any(...)`) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-397-BB-01` | Phân hoạch | obj: P1; user: P2 | — | user(pk=1, is_anonymous=False), obj=None | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-02` | Phân hoạch | obj: P2; user: P2 | obj._state.adding=True | user(pk=1, is_anonymous=False), obj chưa lưu | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-03` | Phân hoạch | obj: P3; user: P1 | obj._state.adding=False, speakers=[user_id=1] | user(pk=1, is_anonymous=True), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-04` | Phân hoạch | obj: P3; user: P2 | obj._state.adding=False, speakers=[user_id=1, user_id=2] | user(pk=1, is_anonymous=False), obj | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-05` | Phân hoạch | obj: P3; user: P3 | obj._state.adding=False, speakers=[user_id=2] | user(pk=1, is_anonymous=False), obj | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-06` | Phân hoạch | obj: P4; user: P2 | wrapper.submission đã lưu, speakers=[user_id=7] | user(pk=7, is_anonymous=False), wrapper | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-07` | Biên | len(obj.speakers.all()) = 0 (biên dưới vòng lặp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[] | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-08` | Cận biên | len(obj.speakers.all()) = 1 (min + 1, khớp) | user(pk=1, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1] | True | Đúng như kết quả mong đợi | **Pass** |
| `V2-397-BB-09` | Cận biên | len(obj.speakers.all()) = 2 (min + 2, khớp ở phần tử thứ 2) | user(pk=2, is_anonymous=False), obj._state.adding=False | speakers=[user_id=1, user_id=2] | True | Đúng như kết quả mong đợi | **Pass** |
