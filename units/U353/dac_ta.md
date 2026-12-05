### U353 `render_template_to_mail`
`mail/domain/render.py:119-148` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template` | tham số | `MailTemplate` | chưa lưu; đã lưu |
| `locale`, `safe_extra_context`, `context_kwargs` | tham số | — | như U284 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mẫu chưa lưu | `ValueError` "render_template_to_mail requires a saved MailTemplate; …" |
| Còn lại | Thư từ U284 với tiêu đề, nội dung, sự kiện của mẫu; gắn `template`, `reply_to`, `bcc` của mẫu |
