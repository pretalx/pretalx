### U284 `render_to_mail`
`mail/domain/render.py:61-102` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `subject_template`, `text_template` | tham số | chuỗi / chuỗi đa ngôn ngữ | placeholder hợp lệ; placeholder không có trong ngữ cảnh |
| `event` | tham số | `Event` hoặc `None` | — |
| `locale` | tham số | str hoặc `None` | — |
| `safe_extra_context`, `context_kwargs` | tham số | dict hoặc `None` | — |

**Output**: `QueuedMail` chưa lưu

| Điều kiện | Kết quả |
|---|---|
| Placeholder không thể điền | `SendMailException` "Experienced KeyError when rendering email text: …" |
| Còn lại | Thư có `event`, `locale`; tiêu đề đã điền và cắt ngắn; nội dung thuần đã điền; nội dung HTML; chưa có người nhận |
