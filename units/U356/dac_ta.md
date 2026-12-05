### U356 `task_send_outbox_mails`
`mail/tasks.py:180-199` · hàm (tác vụ nền) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event_id` | tham số | int | sự kiện có thật |
| `mail_pks` | tham số | list int | — |
| `requestor_id` | tham số | int hoặc `None` | `None`; id có / không tồn tại |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Kết quả gửi các thư trong hộp thư đi của sự kiện, có cập nhật tiến độ |
| Có `requestor_id` tồn tại | Người thực hiện = người dùng đó |
| Còn lại | Người thực hiện = `None` |
