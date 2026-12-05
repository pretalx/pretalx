### U274 `generate_script_tag`
`common/templatetags/vite.py:27-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `path` | tham số | str | đường dẫn file JS |
| `attrs` | tham số | dict | rỗng; có thuộc tính |
| `VITE_DEV_MODE` | cấu hình | bool | True; False |
| `VITE_DEV_SERVER`, `STATIC_URL` | cấu hình | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `VITE_DEV_MODE` = True | `<script k="v" … src="<VITE_DEV_SERVER + path>"></script>` |
| False | `<script k="v" … src="<STATIC_URL + path>"></script>` |
