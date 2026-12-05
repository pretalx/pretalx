### U137 `PretalxTable.has_event_permission`
`common/tables/table.py:163-171` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `permission` | tham số | str hoặc rỗng | rỗng; tên đầy đủ có `.`; tên ngắn |
| `self.event` | self | `Event` hoặc rỗng | — |
| `self.user` | self | `User` hoặc rỗng | rỗng; chưa lưu (không `pk`); có |
| `Meta.model` | self | lớp model | không có; không có `get_perm`; có |
| quyền của người dùng | DB | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Thiếu quyền, sự kiện, người dùng, hoặc người dùng không có `pk` | `False` |
| Tên ngắn và model không có / không có `get_perm` | `False` |
| Còn lại | `True` nếu người dùng có quyền (tên đầy đủ, hoặc tên ngắn đổi qua model) trên sự kiện; ngược lại `False` |
