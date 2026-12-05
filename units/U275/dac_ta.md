### U275 `get_database_info`
`common/update_check.py:35-46` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| kết nối CSDL | môi trường | — | đọc được loại và phiên bản; lỗi |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Đọc được | `{"type": <loại>, "version": "<các phần nối bằng .>"}` |
| Lỗi | Ghi log debug; giá trị chưa đọc được giữ `"unknown"` |
