### V2-335 `EventWizard.dispatch`
`orga/views/event.py:615-618` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.has_permission()` | trạng thái `self` | `bool` | `True` (có quyền tạo event); `False` (không có quyền) |
| `self.organisers.exists()` | trạng thái `self` | `bool` | `True` (có ít nhất 1 organiser); `False` (không có organiser nào) |
| `request`, `*args`, `**kwargs` | tham số | `HttpRequest`, tuple, dict | tham số truyền tiếp cho `super().dispatch` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.has_permission()` là `True` và `self.organisers.exists()` là `False` | Ném ngoại lệ `PermissionDenied` |
| `self.has_permission()` là `False` hoặc `self.organisers.exists()` là `True` | Gọi và trả về kết quả của `super().dispatch(request, *args, **kwargs)` |
