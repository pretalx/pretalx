### V2-246 `settings_keys`
`common/log.py:96-106` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `forms` | tham số | các lớp form | không có form; form có / không có `Meta.json_fields`; có / không có `Meta.hierarkey_fields` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có form | `[]` |
| Mỗi cặp `tên → đường_dẫn` trong `json_fields` | Thêm `"<đường_dẫn>.<tên>"` |
| Mỗi tên trong `hierarkey_fields` | Thêm `"settings.<tên>"` |
| Luôn luôn | Giữ thứ tự: theo form, trong mỗi form các khóa JSON trước, khóa `settings` sau |
