### U249 `MailDetail.form_valid`
`orga/views/mails.py:329-348` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` (trường `form` trong dữ liệu) | request | str | `send`; khác / không có (`save`) |
| lỗi cấu hình gửi thư | môi trường | list | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu thư (gắn sự kiện) |
| `send`, có lỗi cấu hình | Thông báo từng lỗi; chuyển hướng tới trang thành công, không gửi |
| `send`, không lỗi | Gửi thư (U096); "The email has been sent."; kết quả của lớp cha |
| `save` | "The email has been saved. When you send it, the updated text will be used."; kết quả của lớp cha |
