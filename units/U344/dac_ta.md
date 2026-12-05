### U344 `CRUDView.permission_object`
`common/views/generic.py:519-523` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.is_generic` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| True | Đối tượng quyền chung (`get_generic_permission_object`) |
| False | Đối tượng quyền riêng (`get_permission_object`) |
