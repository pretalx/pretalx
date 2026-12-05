### U139 `CRUDView.get_url_pattern`
`common/views/generic.py:628-640` · phương thức lớp · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `url_base` | tham số | str | — |
| `action` | tham số | str | `list`; `create`; `detail`; `update`; `delete`; khác |
| `detail_is_update`, `path_converter`, `lookup_field` | lớp | — | `detail_is_update` True / False |

**Output** (`<k>` = `<path_converter:lookup_field>`)

| Điều kiện | Kết quả |
|---|---|
| `list` | `"<base>/"` |
| `create` | `"<base>/new/"` |
| `detail`, hoặc `update` khi `detail_is_update` | `"<base>/<k>/"` |
| `update` | `"<base>/<k>/edit/"` |
| `delete` | `"<base>/<k>/delete/"` |
| Khác | `None` |
