### U343 `CreateOrUpdateView.get_log_action`
`common/views/generic.py:190-191` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.permission_action` | self | str | `"create"`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `"create"` | `".create"` |
| Còn lại | `".update"` |
