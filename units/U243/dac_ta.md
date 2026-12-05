### U243 `mail_backend_for_event`
`mail/domain/smtp.py:39-57` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cài đặt mail của sự kiện | DB | dict | `smtp_use_custom` True / False; host, port, tài khoản, mật khẩu, TLS, SSL |
| `force_custom` | tham số | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `smtp_use_custom` hoặc `force_custom` | `CustomSMTPBackend` với thông số của sự kiện; timeout 10 giây nếu `force_custom`, ngược lại 600 giây |
| Còn lại | Backend mặc định toàn hệ thống |
