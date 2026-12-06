### V2-262 `TableFilterSet.is_set`
`common/tables/filters.py:540-545` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | str | tên bộ lọc có trong `self.filters` hoặc không tồn tại |
| `self.filters` | thuộc tính `self` | dict[str, Filter] | ánh xạ `name` tới đối tượng filter có `has_value(value)` và `is_default(value)`, hoặc không có `name` |
| `self.values` | thuộc tính `self` | dict[str, Any] | chứa giá trị tương ứng với `name` (hoặc thiếu khóa `name`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.filters.get(name)` falsy (`None`) | Trả về `False` |
| Filter tồn tại, `has_value(value)` là `True` và `is_default(value)` là `False` | Trả về `True` |
| Filter tồn tại, `has_value(value)` là `False` hoặc `is_default(value)` là `True` | Trả về `False` |
| Filter tồn tại nhưng `name` không có trong `self.values` | Ném `KeyError` |
