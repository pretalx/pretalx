### V2-215 `SubmitterAccessCodeViewSet.perform_destroy`
`api/views/access_code.py:51-56` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `instance` | tham số | `SubmitterAccessCode` (object) | mã truy cập có thể xóa (`can_delete_access_code(instance) == True`); mã truy cập đã được sử dụng (`can_delete_access_code(instance) == False`) |

**Output**: `None` hoặc ném `rest_framework.exceptions.ValidationError`

| Điều kiện | Kết quả |
|---|---|
| `can_delete_access_code(instance)` là `False` | Ném `exceptions.ValidationError("You cannot delete an access code that has been used already.")` và không gọi `super().perform_destroy` |
| `can_delete_access_code(instance)` là `True` | Gọi `super().perform_destroy(instance)` và trả về `None` |
