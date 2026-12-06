### V2-282 `has_event_access_perm`
`common/views/mixins.py:153-157` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | chứa `request.user` (có `has_perm(permission, obj)` trả về `True`/`False`) và ngữ cảnh để `get_event_access_user(request)` trả về `User` hoặc `None` |
| `permission` | tham số | str | tên quyền cần kiểm tra (VD `"event.view_event"`) |
| `obj` | tham số | object \| None | đối tượng đích để kiểm tra quyền |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request.user.has_perm(permission, obj)` là `True` | Trả về `True` (không gọi `get_event_access_user`) |
| `request.user.has_perm(...)` là `False` và `get_event_access_user(request)` trả về user có quyền | Trả về `True` |
| `request.user.has_perm(...)` là `False` và `get_event_access_user(request)` trả về `None` hoặc user không có quyền | Trả về `False` |
