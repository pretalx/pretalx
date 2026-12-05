### U283 `can_change_any_organiser_settings`
`event/rules.py:66-70` · hàm (predicate) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user.is_administrator` | tham số | bool | True; False |
| nhóm của người dùng | DB | list `Team` | rỗng; không nhóm nào có quyền sửa cài đặt tổ chức; có ít nhất một |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Quản trị viên | `True` |
| Có nhóm có quyền sửa cài đặt tổ chức | `True` |
| Còn lại | `False` |
