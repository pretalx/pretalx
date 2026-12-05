### U152 `FunctionOrderMixin.__init__`
`common/tables/columns.py:62-85` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `order_by` | tham số | dict, list/tuple, một phần tử, hoặc rỗng | rỗng / `None`; dict; một chuỗi; một biểu thức; list gồm chuỗi và biểu thức (có thể bọc một hay nhiều lớp `Transform`) |

**Output** (trạng thái cột)

| Điều kiện | Kết quả |
|---|---|
| `order_by` rỗng | `order_function_lookup` = `{}`; lớp cha nhận `order_by` như cũ |
| Dict | `order_function_lookup` = bản sao dict; lớp cha nhận danh sách khóa |
| Một phần tử không phải list/tuple | Được bọc thành tuple rồi xử lý như danh sách |
| Phần tử là chuỗi | Giữ nguyên trong danh sách |
| Phần tử là biểu thức | Lấy tên trường gốc (bỏ qua các lớp `Transform`); `order_function_lookup[tên]` = biểu thức; danh sách nhận tên trường |
