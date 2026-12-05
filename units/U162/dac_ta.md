### U162 `OrgaTableMixin.get_table_pagination`
`common/views/generic.py:712-728` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table.is_dragsort` | tham số | bool | True; False |
| tham số `paginate` | request | str | `"0"`; khác |
| `self.is_table_print` | self | bool | True; False |
| cấu hình phân trang của lớp cha | self | dict hoặc False | — |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| số dòng yêu cầu trên URL | request | int hoặc rỗng | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bảng kéo thả | `False` |
| Đang in và `paginate=0` | `False` |
| Còn lại | Cấu hình phân trang của lớp cha |
| Có phân trang, đã đăng nhập, có số dòng yêu cầu | Lưu số dòng vào tùy chọn `tables.<tên bảng>.page_size` của người dùng |
