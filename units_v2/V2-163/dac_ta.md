### V2-163 `error_view`
`common/views/errors.py:106-123` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `status_code` | tham số | int | 4031; 500; 400; 403; 404; giá trị khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| 4031 | Hàm xử lý lỗi CSRF |
| 500 | Hàm xử lý lỗi 500 |
| 400 / 403 / 404 | Hàm view gọi trang lỗi tương ứng với ngoại lệ `SuspiciousOperation` / `PermissionDenied` / `Http404` |
| Giá trị khác | `KeyError` |
