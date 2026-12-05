### U319 `SpeakerViewSet.can_change_submissions`
`api/views/speaker.py:94-98` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| quyền `submission.orga_update_submission` | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Giá trị rỗng (`None`) |
| Có sự kiện | `True` nếu người dùng có quyền sửa bài của sự kiện, ngược lại `False` |
