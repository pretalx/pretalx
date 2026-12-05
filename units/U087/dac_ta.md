### U087 `check_system_email`
`common/checks.py:118-158` · hàm (Django system check) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `app_configs` | tham số | list hoặc `None` | rỗng; có giá trị |
| `MAILERS["default"]["OPTIONS"]` | môi trường | dict hoặc không có | không có (không dùng SMTP); có |
| `host`, `port` trong OPTIONS | môi trường | str / int | rỗng; có giá trị |
| `use_tls`, `use_ssl` trong OPTIONS | môi trường | bool | không bật; bật một; bật cả hai |
| `settings.MAIL_FROM` | môi trường | str | rỗng; địa chỉ có `@`; chuỗi không chứa địa chỉ có `@` |

**Output** (danh sách thông báo; các dòng dưới có thể cùng xuất hiện)

| Điều kiện | Kết quả |
|---|---|
| `app_configs` có giá trị | `[]` |
| Có trường thiếu trong `mail.host`, `mail.port` (chỉ xét khi có OPTIONS), `mail.from` | WARNING `pretalx.W003` "Missing email configuration: <các trường thiếu, ngăn bởi dấu phẩy>" |
| Bật cả `use_tls` và `use_ssl` | ERROR `pretalx.E002` "Both mail.tls and mail.ssl are set, …" |
| `MAIL_FROM` có giá trị nhưng phần địa chỉ không có `@` | ERROR `pretalx.E003` "MAIL_FROM is set but does not contain a valid email address." |
| Không vi phạm gì | `[]` |
