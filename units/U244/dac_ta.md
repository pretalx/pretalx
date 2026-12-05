### U244 `MailTemplateForm.__init__`
`mail/interfaces/forms/template.py:19-29` · phương thức (khởi tạo) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số hoặc thuộc tính lớp | `Event` hoặc rỗng | có; không |
| mẫu thư (`instance`) | tham số | `MailTemplate` | đã gắn sự kiện; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | `TypeError("MailTemplateForm requires `event`")` |
| Còn lại | Form dùng ngôn ngữ của sự kiện; `subject` và `text` bắt buộc |
| Mẫu chưa gắn sự kiện | Gắn sự kiện vào mẫu |
