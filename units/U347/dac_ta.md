### U347 `OrgaTableMixin.get_table_kwargs`
`common/views/generic.py:704-710` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event`, `request.user` | request | — | có; không có thuộc tính |
| `self.filterset` | self | `TableFilterSet` hoặc rỗng | có; rỗng / không có |

**Output**: dict tham số khởi tạo bảng

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Tham số của lớp cha + `event`, `user` (thiếu thì `None`) |
| Có `filterset` | Thêm `filterset` |
