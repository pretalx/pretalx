### V2-344 `TeamView.perform_delete`
`orga/views/organiser.py:172-185` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | trạng thái `self` | `Team` | đối tượng nhóm có `log_action(...)`, `invites.all().delete()`, `delete()` |
| `self.request` | trạng thái `self` | `HttpRequest` | có `user` và `organiser` |
| `check_access_permissions(self.request.organiser)` | phụ thuộc đầu vào từ trạng thái `organiser` | `list[tuple[Any, str]]` | danh sách rỗng `[]`, 1 cảnh báo, hoặc nhiều cảnh báo (`>= 2`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `warnings` rỗng (`[]`) | Trong `transaction.atomic()`: ghi log `"pretalx.team.delete"` (`person=self.request.user, orga=True`), xóa toàn bộ `invites`, xóa `self.object`, gắn `messages.success(self.request, "The team was removed.")`; không gọi `messages.warning`; trả về `True` |
| `warnings` có `n >= 1` phần tử | Thực hiện các thao tác xóa & thông báo thành công như trên, sau đó gọi `messages.warning(self.request, message)` cho từng phần tử `(code, message)` theo đúng thứ tự; trả về `True` |
