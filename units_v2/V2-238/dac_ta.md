### V2-238 `CssField.has_changed`
`common/forms/fields.py:238-242` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.disabled` | self | bool | True; False |
| `data` | tham số | cặp (file tải lên, văn bản) | có file; không có file |
| `initial` | tham số | giá trị ban đầu | văn bản ban đầu giống / khác văn bản mới |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trường bị vô hiệu hóa | `False` |
| Có file tải lên | `True` |
| Không có file, văn bản khác văn bản ban đầu | `True` |
| Không có file, văn bản giống văn bản ban đầu | `False` |
