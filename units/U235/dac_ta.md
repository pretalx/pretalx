### U235 `task_generate_thumbnails`
`common/tasks.py:33-51` · hàm (tác vụ nền) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model`, `pk`, `field` | tham số | str, int, str | trỏ tới ảnh có / không có |
| tạo ảnh thu nhỏ cho mỗi kích thước | — | — | thành công; lỗi `OSError` / `SyntaxError` / `ValueError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm được ảnh | Không làm gì |
| Còn lại | Tạo ảnh thu nhỏ cho mọi kích thước |
| Một kích thước lỗi | Ghi log kích thước đó, tiếp tục kích thước sau |
