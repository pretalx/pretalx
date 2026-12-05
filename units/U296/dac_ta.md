### U296 `SubmissionDelete.action_text`
`orga/views/submission.py:336-346` · thuộc tính · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| slot của bài trong lịch hiện tại | DB | QuerySet hoặc `None` | `None`; rỗng; có |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| Có slot | "This session is part of the current schedule. All its schedule slots will also be deleted. You may want to set it to the "withdrawn" state instead." |
| Còn lại | Cảnh báo xóa mặc định |
