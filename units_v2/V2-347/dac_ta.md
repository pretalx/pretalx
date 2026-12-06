### V2-347 `ReviewSubmissionDelete.action_object_name`
`orga/views/review.py:756-759` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | trạng thái `self` | `Review \| None` | `None` hoặc đối tượng review có `user` (có phương thức `get_display_name()`) |
| `self.request.user` | trạng thái `self.request` | `User` | người dùng hiện tại: trùng hoặc khác `self.object.user` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.object` truthy và `self.object.user != self.request.user` | Chuỗi `"{name}'s review"` với `name = self.object.user.get_display_name()` |
| `self.object` là `None` hoặc `self.object.user == self.request.user` | Chuỗi `"Your review"` |
