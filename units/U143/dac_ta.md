### U143 `CfPEditorMixin._get_ordered_field_keys`
`orga/views/cfp.py:961-973` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `fields_config` | tham số | list dict | rỗng; có (mục có / không có `key`) |
| `step_fields` | tham số | iterable khóa | — |
| `always_required` | tham số | tập hoặc `None` | — |

**Output**: list khóa

| Điều kiện | Kết quả |
|---|---|
| `fields_config` rỗng | Các khóa của `step_fields` theo thứ tự |
| Có cấu hình | Khóa theo thứ tự cấu hình (bỏ mục không có `key`) |
| — Khóa của bước chưa có trong cấu hình, thuộc `always_required` | Chèn lên đầu |
| — Khóa chưa có, không bắt buộc | Thêm vào cuối |
