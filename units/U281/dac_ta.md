### U281 `_is_samesite_referer`
`common/views/redirect.py:17-28` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| header `Referer` | request | str | không có; thiếu scheme hoặc host; cùng scheme và host với request; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có Referer | `False` |
| Referer thiếu scheme hoặc host | `False` |
| Scheme và host trùng request | `True` |
| Còn lại | `False` |
