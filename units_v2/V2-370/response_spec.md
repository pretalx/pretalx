# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-370` (`User.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/models/user.py`

Dưới đây là đặc tả Input / Output của unit `User.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-370 `User.clean`
`person/models/user.py:171-177` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.email` | trạng thái `self` | str \| None | chuỗi không rỗng (có thể chứa chữ hoa / khoảng trắng đầu cuối); chuỗi rỗng `""` hoặc `None` |
| `self._state.adding` | trạng thái `self` | bool | `True` (người dùng mới); `False` (người dùng đã tồn tại trong DB) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.email` không rỗng | Gọi `super().clean()`, chuẩn hóa `self.email = self.email.lower().strip()`, gọi `validate_email_unique(self.email, exclude_user=None if self._state.adding else self)` |
| `self.email` rỗng `""` hoặc `None` | Gọi `super().clean()`, giữ nguyên `self.email`, gọi `validate_email_unique(self.email, exclude_user=None if self._state.adding else self)` |
