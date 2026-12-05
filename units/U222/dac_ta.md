### U222 `validate_resource_link_xor_file`
`submission/validators/resource.py:8-14` · hàm · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `link` | tham số | str hoặc rỗng | rỗng; có |
| `resource` | tham số | file hoặc rỗng | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có cả hai | `ValidationError` "Please either provide a link or upload a file, you cannot do both!" |
| Không có cả hai | `ValidationError` "Please provide a link or upload a file!" |
| Đúng một | `None` |
