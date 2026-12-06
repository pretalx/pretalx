### V2-183 `RoomView.get_generic_title`
`orga/views/schedule.py:474-482` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | đối tượng có `.name` \| `None` | đối tượng Room hợp lệ (truthy, có thuộc tính `name`); `None` (falsy) |
| `self.action` | thuộc tính `self` | `str` | `"create"`; các giá trị hành động khác (`"list"`, `"update"`, `""`, ...) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `instance` truthy | `_("Room") + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"` |
| `instance` là `None` và `self.action == "create"` | `_("New room")` |
| `instance` là `None` và `self.action != "create"` | `_("Rooms")` |
