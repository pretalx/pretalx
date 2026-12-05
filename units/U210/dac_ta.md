### U210 `task_process_image`
`common/tasks.py:17-30` · hàm (tác vụ nền) · CC 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `model`, `pk`, `field` | tham số | str, int, str | trỏ tới ảnh có / không có |
| `name` | tham số | str hoặc `None` | `None`; trùng tên ảnh hiện tại; khác |
| `generate_thumbnail` | tham số | bool | — |
| xử lý ảnh | — | — | thành công; lỗi `OSError` / `SyntaxError` / `ValueError` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm được ảnh | Không làm gì |
| `name` khác `None` và khác tên ảnh hiện tại | Không làm gì (ảnh đã bị thay) |
| Còn lại | Ảnh được xử lý (U052) không giới hạn phạm vi sự kiện |
| Xử lý lỗi | Ghi log "Could not process image …", không ném lỗi |
