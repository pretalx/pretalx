### U315 `MailTemplateSerializer.validate_subject`
`api/serializers/mail.py:22-25` · phương thức (validator) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str | không có placeholder; placeholder hợp lệ với mẫu; placeholder không hợp lệ |
| `self.instance` | self | `MailTemplate` hoặc `None` | đang sửa mẫu có sẵn; tạo mẫu mới (dùng mẫu tạm gắn `self.event`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi placeholder trong `value` hợp lệ với mẫu | Trả về `value` nguyên vẹn |
| Có placeholder không hợp lệ | `ValidationError` |
