### U251 `is_only_reviewer`
`person/rules.py:28-35` · predicate · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | `None`; vô danh; đã đăng nhập |
| `obj` | tham số | đối tượng có `event` | — |
| quyền trong sự kiện | DB | set | có / không `is_reviewer`; có / không `can_change_submissions` |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Không có người dùng hoặc vô danh | `False` |
| Có `is_reviewer` và không có `can_change_submissions` | `True` |
| Còn lại | `False` |
