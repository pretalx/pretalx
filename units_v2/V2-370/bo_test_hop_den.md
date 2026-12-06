# Kiểm thử Hộp đen hợp nhất — V2-370 (`User.clean`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_370_User_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Email người dùng (`self.email`) | Độ dài chuỗi (bước nhảy 1 ký tự) | `"user@example.com"` (16 ký tự) | 0 ký tự (`""`) (không thể < 0), 1 ký tự (`"A"`) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Trạng thái bản ghi mới (`self._state.adding` = `True`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email người dùng (`self.email`) | P1: chuỗi không rỗng (độ dài ≥ 1, có chữ hoa/khoảng trắng) → chuẩn hóa `lower().strip()`; P2: chuỗi rỗng `""` hoặc `None` → giữ nguyên | — |
| Trạng thái bản ghi mới (`self._state.adding`) | P1: `True` → `exclude_user=None`; P2: `False` → `exclude_user=self` | — (kiểu bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-370-BB-01` | Phân hoạch | self.email: P1; _state.adding: P1 | super().clean và validate_email_unique được stub | self.email="  Alice@Example.COM  ", adding=True | self.email == "alice@example.com"; super().clean() được gọi; validate_email_unique("alice@example.com", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-02` | Phân hoạch | self.email: P1; _state.adding: P2 | super().clean và validate_email_unique được stub | self.email="Bob@Test.Org", adding=False | self.email == "bob@test.org"; validate_email_unique("bob@test.org", exclude_user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-03` | Phân hoạch | self.email: P2 (""); _state.adding: P1 | super().clean và validate_email_unique được stub | self.email="", adding=True | self.email == ""; validate_email_unique("", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-04` | Phân hoạch | self.email: P2 (None); _state.adding: P2 | super().clean và validate_email_unique được stub | self.email=None, adding=False | self.email is None; validate_email_unique(None, exclude_user=user) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-05` | Biên | độ dài self.email = 0 ("") | super().clean và validate_email_unique được stub | self.email="", adding=True | Bỏ qua chuẩn hóa, self.email == "", gọi validate_email_unique("", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
| `V2-370-BB-06` | Cận biên | độ dài self.email = 1 ("A") | super().clean và validate_email_unique được stub | self.email="A", adding=True | Chuẩn hóa self.email == "a", gọi validate_email_unique("a", exclude_user=None) | Đúng như kết quả mong đợi | **Pass** |
