### U219 `SpeakerLoginInfoForm.clean`
`person/interfaces/forms/auth.py:185-200` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `email` | form | — | đổi; không đổi |
| `password` | form | str | rỗng; có |
| `old_password` | form | str | rỗng; có; đã có lỗi |

**Output**: dữ liệu đã làm sạch

| Điều kiện | Kết quả |
|---|---|
| Đổi email hoặc có mật khẩu mới, `old_password` rỗng và chưa có lỗi | Lỗi `pw_current_required` ở `old_password` |
| Còn lại | Không thêm lỗi |
