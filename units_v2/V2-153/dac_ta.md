### V2-153 `CachedFile.build_absolute_url`
`common/models/file.py:59-69` · phương thức tĩnh (`@staticmethod`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `file_field` | tham số | `FieldFile` / `Any` | falsy (`None`, `""`, trường chưa gán tệp); truthy có thuộc tính `.url` hợp lệ; truthy nhưng truy cập `.url` phát sinh `AttributeError` hoặc `ValueError` |
| `request` | tham số | `HttpRequest \| None` | đối tượng request hỗ trợ `build_absolute_uri(url)`; `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `file_field` falsy | `None` |
| Truy cập `file_field.url` phát sinh `AttributeError` hoặc `ValueError` | `None` |
| `request` là `None` | `None` |
| `file_field.url` hợp lệ và `request` khác `None` | `request.build_absolute_uri(file_field.url)` |
