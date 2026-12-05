### U077 `save_draft`
`mail/domain/queue.py:25-59` · hàm · CC 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `mail` | tham số | `QueuedMail` chưa lưu | có / không có `to` sẵn |
| `to` | tham số | str hoặc `None` | — |
| `to_speakers` | tham số | iterable hoặc `None` | `None`; có diễn giả có / không có email hiệu lực |
| `submissions` | tham số | iterable hoặc rỗng | — |
| `attachments` | tham số | list hoặc `None` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Diễn giả không có email | Ghi nhật ký `pretalx.mail.skipped` (kèm tiêu đề) cho diễn giả đó, cảnh báo log, loại khỏi danh sách |
| `to` khác `None` | Ghi đè `mail.to` |
| Không có `to` và không còn diễn giả | `None`, không lưu |
| `attachments` khác `None` | Ghi đè tệp đính kèm |
| Còn lại | Lưu thư mới ở trạng thái nháp; gắn diễn giả và bài; trả `mail` |
