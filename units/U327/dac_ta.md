### U327 `get_thumbnail_field_name`
`common/image.py:187-191` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `image.field.name` | tham số | str | tên trường ảnh, ví dụ `avatar` |
| `size` | tham số | str | `"default"`; giá trị khác (ví dụ `"tiny"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `size` = `"default"` | `"<tên>_thumbnail"` |
| Còn lại | `"<tên>_thumbnail_<size>"` |
