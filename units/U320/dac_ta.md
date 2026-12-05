### U320 `SpeakerViewSet.get_serializer_context`
`api/views/speaker.py:117-130` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| quyền `submission.orga_list_submission` | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Context mặc định, không thêm khóa |
| Có sự kiện | Thêm `questions` (câu hỏi người dùng được xem), `submissions` (bài người dùng được xem) |
| Có sự kiện, người dùng có quyền liệt kê bài | `public_tags` = `public_resources` = False |
| Có sự kiện, không có quyền | `public_tags` = `public_resources` = True |
