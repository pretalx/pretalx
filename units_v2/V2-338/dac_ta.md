### V2-338 `TableExportView.table_picker_form`
`orga/views/exports.py:89-94` · thuộc tính (cached) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.export_table_class` | self | lớp bảng hoặc rỗng | đã chọn; chưa |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đã chọn bảng | `None` |
| Chưa | Form chọn bảng với các lựa chọn được phép |
