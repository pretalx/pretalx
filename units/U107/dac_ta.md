### U107 `PreferencesView.post`
`orga/views/person.py:185-235` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| thân request | request | JSON | không phải JSON; JSON hợp lệ |
| `table_name` | JSON | str | thiếu / rỗng; có |
| `reset` | JSON | bool | True; False / thiếu |
| `columns` | JSON | list hoặc khác | thiếu / `null`; list; không phải list |
| `ordering` | JSON | list hoặc khác | thiếu / `null`; list rỗng; list khác rỗng; không phải list |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| JSON không hợp lệ | 400 `{"error": "Invalid JSON"}` |
| Thiếu `table_name` | 400 `{"error": "table_name is required"}` |
| `reset` | Xóa tùy chọn cột và thứ tự của bảng; `{"success": true}` |
| `columns` không phải list | 400 `{"error": "columns must be a list"}` |
| `ordering` không phải list | 400 `{"error": "ordering must be a list"}` |
| Còn lại | Lưu `columns` nếu có; `ordering` khác rỗng thì lưu, rỗng thì xóa; `{"success": true}` |
| Lỗi `ValueError` / `KeyError` / `AttributeError` | 500 `{"error": "<thông điệp>"}` |
