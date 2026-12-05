### U330 `CachedFile.session_key_for_request`
`common/models/file.py:43-46` · phương thức tĩnh · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| khóa phiên | request | str hoặc rỗng | có; rỗng / `None` |
| `salt` | tham số | str | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có khóa phiên | `"<khóa>!<salt>"` |
| Không có | `None` |
