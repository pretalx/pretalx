### V2-343 `TeamView.form_handler`
`orga/views/organiser.py:150-153` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | trạng thái `self` | `str \| None` | `"update"` hoặc giá trị khác (`"create"`, `"detail"`, `None`) |
| `request` | tham số | `HttpRequest` | `request.POST.get("form")` bằng `"invite"` hoặc giá trị khác / không có |
| `*args, **kwargs` | tham số | vị trí / từ khóa | các tham số bổ sung chuyển tiếp cho `super().form_handler` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.action == "update"` và `request.POST.get("form") == "invite"` | Gọi và trả về `self.invite_form_handler(request)` |
| Các trường hợp còn lại | Gọi và trả về `super().form_handler(request, *args, **kwargs)` |
