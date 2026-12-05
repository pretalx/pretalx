### U090 `PretalxTable.order_by` (setter)
`common/tables/table.py:305-335` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | str (phẩy ngăn cách), list/tuple, hoặc `None` | `None`; tên cột sắp xếp được; tên không tồn tại / không sắp xếp được; 1 cột; nhiều cột |
| `self._ordering_applied` | self | bool | True; False |
| `self._order_by` hiện tại | self | tuple | < 2 mức; ≥ 2 mức |

**Output** (`self._order_by`)

| Điều kiện | Kết quả |
|---|---|
| `_ordering_applied` = False | Dùng setter mặc định của django_tables2 (có sắp xếp lại dữ liệu) |
| `_ordering_applied` = True | Không sắp xếp lại dữ liệu; chỉ đổi giá trị hiển thị |
| — `value` = `None` | `_order_by` rỗng |
| — Luôn luôn | Chỉ giữ cột có trong bảng và sắp xếp được |
| — Còn đúng 1 cột hợp lệ và thứ tự cũ có ≥ 2 mức | Cột mới làm mức chính, nối các mức phụ cũ không trùng cột, tối đa `MAX_SORT_LEVELS` mức |
| — Còn lại | `_order_by` = các cột hợp lệ |
