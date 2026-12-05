### U205 `TableExport.config`
`common/models/exports.py:64-73` · thuộc tính · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `table`, `serializer` | self (DB) | str | — |
| `columns`, `ordering` | self (DB) | list hoặc `None` | `None`; list |
| `filters`, `serializer_options` | self (DB) | dict hoặc `None` | `None`; dict |

**Output**: dict cấu hình

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{table, columns, ordering, filters, serializer, serializer_options}`; `table`, `serializer` giữ nguyên |
| Trường list / dict là `None` | Thành `[]` / `{}` |
| Trường list / dict có giá trị | Bản sao (sửa bản sao không ảnh hưởng đối tượng) |
