### U230 `TablePreferencesForm._is_configurable`
`common/forms/tables.py:92-99` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | str | thuộc danh sách cột miễn trừ của bảng; `"code"`; tên khác |
| `column` | tham số | cột | có / không đánh dấu `exclude_from_export`; có / không đánh dấu `export_only` |
| `self.export` | self | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cột thuộc danh sách miễn trừ | `False` |
| `export` = True | `True` khi cột không bị loại khỏi xuất và không phải `code`; ngược lại `False` |
| `export` = False | `True` khi cột không phải cột chỉ dùng để xuất; ngược lại `False` |
