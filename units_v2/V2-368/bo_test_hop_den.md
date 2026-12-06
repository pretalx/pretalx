# Kiểm thử Hộp đen hợp nhất — V2-368 (`SpeakerProfile.get_display_name`)

- **File nguồn:** `src/pretalx/person/models/profile.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_368_SpeakerProfile_get_display_name.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Tên hồ sơ diễn giả (`self.name`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"Nguyen Van A"` (12 ký tự) | 0 ký tự (`""`) (không thể < 0), 1 ký tự (`"A"`) |
| Tên tài khoản người dùng (`self.user.name`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"Nguyen Van B"` (12 ký tự) | 0 ký tự (`""`) (không thể < 0), 1 ký tự (`"B"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Tài khoản liên kết (`self.user`), Cho phép rỗng (`allow_empty`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tên hồ sơ diễn giả (`self.name`) | P1: chuỗi không rỗng (độ dài ≥ 1) → ưu tiên trả về; P2: chuỗi rỗng `""` hoặc `None` → dự phòng sang `self.user.name` | — |
| Tài khoản liên kết (`self.user`) | P1: có đối tượng tài khoản; P2: `None` | — |
| Tên tài khoản người dùng (`self.user.name`) | P1: chuỗi không rỗng (độ dài ≥ 1); P2: chuỗi rỗng `""` hoặc `None` | — |
| Cho phép rỗng (`allow_empty`) | P1: `False` (mặc định); P2: `True` | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-368-BB-01` | Phân hoạch | self.name: P1; self.user: P1; self.user.name: P1; allow_empty: P1 | — | self.name="Alice", self.user.name="Bob", allow_empty=False | Trả về "Alice" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-02` | Phân hoạch | self.name: P2; self.user: P1; self.user.name: P1; allow_empty: P1 | — | self.name="", self.user.name="Bob", allow_empty=False | Trả về "Bob" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-03` | Phân hoạch | self.name: P2; self.user: P2 (None); allow_empty: P2 | — | self.name=None, self.user=None, allow_empty=True | Trả về "" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-04` | Phân hoạch | self.name: P2; self.user: P1; self.user.name: P2 (""); allow_empty: P1 | — | self.name="", self.user.name="", allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-05` | Phân hoạch | self.name: P2; self.user: P2 (None); allow_empty: P1 | — | self.name=None, self.user=None, allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-06` | Biên | độ dài self.name = 0 (""), self.user=None, allow_empty=False | — | self.name="", self.user=None, allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-07` | Cận biên | độ dài self.name = 1 ("A"), self.user=None, allow_empty=False | — | self.name="A", self.user=None, allow_empty=False | Trả về "A" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-08` | Biên | độ dài self.user.name = 0 (""), self.name="", allow_empty=False | — | self.name="", self.user.name="", allow_empty=False | Trả về "Unnamed speaker" | Đúng như kết quả mong đợi | **Pass** |
| `V2-368-BB-09` | Cận biên | độ dài self.user.name = 1 ("B"), self.name="", allow_empty=False | — | self.name="", self.user.name="B", allow_empty=False | Trả về "B" | Đúng như kết quả mong đợi | **Pass** |
