### U164 `AsyncTaskProgressMixin._check_task_progress`
`common/views/mixins.py:719-748` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `async_id` | request | str | phải có |
| trạng thái tác vụ | Celery | — | chưa xong (`PROGRESS` có thông tin dict / trạng thái khác); xong thành công; xong thất bại |
| header `HX-Request` | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Xong thành công | Xử lý kết quả; chuyển hướng tới URL thành công |
| Xong thất bại | Thông báo lỗi; chuyển hướng tới URL lỗi |
| — HTMX | Chuyển hướng kiểu HTMX |
| — Không HTMX | Chuyển hướng thường |
| Chưa xong | Ngữ cảnh gồm `async_id`, `back_url`, `async_task_title`; thêm các khóa tiến độ nếu trạng thái `PROGRESS` với thông tin dict |
| — HTMX | Fragment tiến độ |
| — Không HTMX | Trang tiến độ |
