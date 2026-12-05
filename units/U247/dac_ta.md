### U247 `ReviewTable.get_can_see_all_reviews`
`orga/tables/submission.py:711-715` · phương thức lớp · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` hoặc rỗng | — |
| `user` | tham số | `User` hoặc rỗng | rỗng; chưa lưu; có (có / không có quyền `list_all_review`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thiếu sự kiện, người dùng, hoặc người dùng chưa lưu | `False` |
| Còn lại | `True` nếu có quyền xem mọi review; ngược lại `False` |
