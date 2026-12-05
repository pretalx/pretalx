### U245 `task_create_mails_for_template`
`mail/tasks.py:147-177` · hàm (tác vụ nền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `template_id` | tham số | int | mẫu có thật |
| `recipients` | tham số | list dict | như U012 |
| `skip_queue` | tham số | bool | True; False |
| gửi từng thư | — | — | thành công; lỗi |

**Output**: dict `{count, render_failures, skip_queue}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tạo thư nháp (U012) trong phạm vi sự kiện, có cập nhật tiến độ; `count` = số thư đã lưu |
| `skip_queue` | Gửi ngay từng thư; thư lỗi được ghi log, không dừng các thư khác |
