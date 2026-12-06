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
