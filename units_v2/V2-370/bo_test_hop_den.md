# Bộ kiểm thử Hộp đen hợp nhất — V2-370 (`User.clean`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_370_User_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.email` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `self.email`: 0 (`""`) vs 1 (`"A"`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self._state.adding`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.email` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chuỗi không rỗng (độ dài ≥ 1, có chữ hoa/khoảng trắng) → chuẩn hóa lower().strip(); P2: chuỗi rỗng "" hoặc None → giữ nguyên | — | độ dài `self.email`: 0 (`""`) vs 1 (`"A"`) |
| `self._state.adding` | bool | Norm (mặc định hợp lệ) | P1: True → exclude_user=None; P2: False → exclude_user=self | — (kiểu bool) | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-370-BB-01` | Phân hoạch | self.email: P1; _state.adding: P1 | super().clean và validate_email_unique được stub | self.email="  Alice@Example.COM  ", adding=True | self.email == "alice@example.com"; super().clean() được gọi; validate_email_unique("alice@example.com", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-02` | Phân hoạch | self.email: P1; _state.adding: P2 | super().clean và validate_email_unique được stub | self.email="Bob@Test.Org", adding=False | self.email == "bob@test.org"; validate_email_unique("bob@test.org", exclude_user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-03` | Phân hoạch | self.email: P2 (""); _state.adding: P1 | super().clean và validate_email_unique được stub | self.email="", adding=True | self.email == ""; validate_email_unique("", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-04` | Phân hoạch | self.email: P2 (None); _state.adding: P2 | super().clean và validate_email_unique được stub | self.email=None, adding=False | self.email is None; validate_email_unique(None, exclude_user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-05` | Biên | độ dài self.email = 0 ("") | super().clean và validate_email_unique được stub | self.email="", adding=True | Bỏ qua chuẩn hóa, self.email == "", gọi validate_email_unique("", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-06` | Cận biên | độ dài self.email = 1 ("A") | super().clean và validate_email_unique được stub | self.email="A", adding=True | Chuẩn hóa self.email == "a", gọi validate_email_unique("a", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
