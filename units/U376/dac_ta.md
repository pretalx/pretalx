### U376 `ReviewDashboard.can_accept_submissions`
`orga/views/review.py:100-107` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài ở trạng thái `SUBMITTED` | DB | — | có; không |
| quyền chấp nhận / từ chối bài | DB | bool | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có bài `SUBMITTED` và có quyền | `True` |
| Còn lại | `False` |
