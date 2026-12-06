### V2-202 `ScheduleFeed.get_object`
`agenda/views/feed.py:18-21` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | `HttpRequest` | có `request.event` và `request.user` với phương thức `has_perm("schedule.list_schedule", request.event)` trả về `True` hoặc `False` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.user.has_perm("schedule.list_schedule", request.event)` là `True` | Trả về `request.event` |
| `request.user.has_perm("schedule.list_schedule", request.event)` là `False` | Ném `Http404` |
