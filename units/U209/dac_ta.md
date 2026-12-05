### U209 `PretalxTable._is_model_field`
`common/tables/table.py:503-512` · phương thức · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `field_name` | tham số | str | trường có trên model; không có |
| `Meta.model` | self | lớp model | không có `Meta`; có `Meta` không có `model`; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có `Meta` hoặc `Meta.model` | `False` |
| Model có trường tên này | `True` |
| Còn lại | `False` |
