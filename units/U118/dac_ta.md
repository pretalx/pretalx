### U118 `RejectInvalidInputMiddleware.process_request`
`common/middleware/security.py:31-52` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| đường dẫn | request | str | có / không có `\x00` |
| chuỗi truy vấn | request | str | có `\x00`; có `%00`; sạch |
| phương thức | request | str | `POST`; khác |
| content type | request | str | `application/x-www-form-urlencoded`; khác (ví dụ multipart) |
| khóa và giá trị POST | request | str | có / không có `\x00` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đường dẫn có `\x00`, hoặc truy vấn có `\x00` / `%00` | `BadRequest("Invalid characters in input.")` |
| POST form-urlencoded có khóa hoặc giá trị chứa `\x00` | `BadRequest("Invalid characters in input.")` |
| Còn lại (kể cả multipart có `\x00`) | `None`, request đi tiếp |
