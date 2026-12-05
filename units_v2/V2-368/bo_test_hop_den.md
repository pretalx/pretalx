# Bộ kiểm thử Hộp đen hợp nhất — V2-368 (`SpeakerProfile.get_display_name`)

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_368_SpeakerProfile_get_display_name.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.name` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `self.name`: 0 (`""`) vs 1 (`"A"`).
  - `self.user / self.user.name` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: độ dài self.user.name: 0 ("") vs 1 ("B").
  - ``self.user` / `self.user.name`` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `self.user.name`: 0 (`""`) vs 1 (`"B"`).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `allow_empty`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.name` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: chuỗi không rỗng (độ dài ≥ 1) → ưu tiên trả về; P2: chuỗi rỗng "" hoặc None → dự phòng sang self.user.name | — | độ dài `self.name`: 0 (`""`) vs 1 (`"A"`) |
| `self.user / self.user.name` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: self.user có và self.user.name không rỗng; P2: self.user là None hoặc self.user.name rỗng/None | — | độ dài self.user.name: 0 ("") vs 1 ("B") |
| `allow_empty` | bool | Norm (mặc định hợp lệ) | P1: False (mặc định); P2: True | — (kiểu bool) | Không có biên số – chỉ phân hoạch |
| ``self.user` / `self.user.name`` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `self.user.name`: 0 (`""`) vs 1 (`"B"`) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-368-BB-01` | Phân hoạch | self.name: P1; self.user: P1; allow_empty: P1 | — | self.name="Alice", self.user.name="Bob", allow_empty=False | Trả về "Alice" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-02` | Phân hoạch | self.name: P2; self.user: P1; allow_empty: P1 | — | self.name="", self.user.name="Bob", allow_empty=False | Trả về "Bob" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-03` | Phân hoạch | self.name: P2; self.user: P2 (user=None); allow_empty: P2 | — | self.name=None, self.user=None, allow_empty=True | Trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-04` | Phân hoạch | self.name: P2; self.user: P2 (user.name="") ; allow_empty: P1 | — | self.name="", self.user.name="", allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-05` | Phân hoạch | self.name: P2; self.user: P2 (user=None); allow_empty: P1 | — | self.name=None, self.user=None, allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-06` | Biên | độ dài self.name = 0 (""), self.user=None, allow_empty=False | — | self.name="", self.user=None, allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-07` | Cận biên | độ dài self.name = 1 ("A"), self.user=None, allow_empty=False | — | self.name="A", self.user=None, allow_empty=False | Trả về "A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-08` | Biên | độ dài self.user.name = 0 (""), self.name="", allow_empty=False | — | self.name="", self.user.name="", allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-09` | Cận biên | độ dài self.user.name = 1 ("B"), self.name="", allow_empty=False | — | self.name="", self.user.name="B", allow_empty=False | Trả về "B" | Đúng như kết quả mong đợi | **Pass** |
