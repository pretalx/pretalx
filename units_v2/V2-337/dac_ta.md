### V2-337 `TableExportView.export_table_class`
`orga/views/exports.py:74-77` · thuộc tính (`@cached_property`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | thuộc tính `self` | `TableExport \| None` | đối tượng export tồn tại (có thuộc tính `.table_class`) hoặc `None` |
| `self.request.event` | thuộc tính `self.request` | `Event` | sự kiện hiện tại |
| `self.request.GET.get("table")` | thuộc tính `self.request` | `str \| None` | tên bảng cần export (vd `"submissions"`) hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.object` truthy (tồn tại) | Trả về `self.object.table_class`, không gọi `get_exportable_table` |
| `self.object` là `None` (falsy) | Gọi và trả về kết quả `get_exportable_table(self.request.event, self.request.GET.get("table"))` |
