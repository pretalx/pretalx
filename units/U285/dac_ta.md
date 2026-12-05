### U285 `MailSettingsForm.__init__`
`mail/interfaces/forms/config.py:86-90` · phương thức (khởi tạo) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| mật khẩu SMTP đã lưu | DB (giá trị đầu) | str hoặc rỗng | rỗng; có |

**Output** (trạng thái form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `stored_password` = mật khẩu đã lưu hoặc `""` |
| Có mật khẩu | Ô mật khẩu hiển thị chuỗi giữ chỗ thay vì mật khẩu thật |
| Không có | Ô mật khẩu giữ nguyên |
