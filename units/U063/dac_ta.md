### U063 `AsyncFileDownloadMixin._check_task_status`
`common/views/mixins.py:587-630` · phương thức · CC 13

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `async_id` | tham số | str | — |
| trạng thái tác vụ | Celery | — | chưa xong; xong thất bại; xong thành công |
| kết quả tác vụ (id file) | Celery | — | rỗng; id không hợp lệ; file hợp lệ thuộc phiên; file không thuộc phiên / không có nội dung |
| header `HX-Request` | request | str | có (HTMX); không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Thành công chỉ khi tác vụ xong, không lỗi, và file tồn tại, có nội dung, thuộc phiên |
| HTMX, chưa xong | Fragment chờ (spinner) |
| HTMX, thành công | Fragment thành công có `download_url` = `<path>?cached_file=<id>` |
| HTMX, xong nhưng không thành công | Fragment lỗi có `back_url` |
| Không HTMX, thành công | Phản hồi tải file |
| Không HTMX, xong nhưng không thành công | Thông báo "Export failed. Please try again."; chuyển hướng tới trang lỗi |
| Không HTMX, chưa xong | Trang chờ |
