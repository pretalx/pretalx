### U302 `get_full_notifications`
`schedule/domain/notifications.py:37-48` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số | `SpeakerProfile` hoặc `None` | `None`; có |
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | không có; có |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Không có lịch hiện tại hoặc không có diễn giả | `{"create": [], "update": []}` |
| Còn lại | `{"create": slot của lịch hiện tại có diễn giả này, "update": []}` |
