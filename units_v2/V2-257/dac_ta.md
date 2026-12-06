### V2-257 `TemplateColumn.value`
`common/tables/columns.py:218-222` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `**kwargs` | tham số | dict | tham số truyền tiếp cho `super().value(**kwargs)` (trả về giá trị ô `result`) |
| `self.placeholder` | thuộc tính `self` | Any (`str \| None`) | chuỗi giữ chỗ (VD `"—"`) hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `super().value(**kwargs) == self.placeholder` | Trả về chuỗi rỗng `""` |
| `super().value(**kwargs) != self.placeholder` | Trả về nguyên giá trị `result` từ `super().value(**kwargs)` |
