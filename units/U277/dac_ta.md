### U277 `OrgaTableMixin.get_queryset`
`common/views/generic.py:662-670` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.table_class.base_queryset` | lớp bảng | phương thức | không có; là bản mặc định của `PretalxTable`; được lớp bảng ghi đè |
| sự kiện, người dùng | request | — | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Lớp bảng ghi đè `base_queryset` | Queryset từ `base_queryset(event, user)` |
| Còn lại | Queryset của lớp cha |
