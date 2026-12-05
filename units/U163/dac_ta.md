### U163 `AsyncFileDownloadMixin.handle_async_download`
`common/views/mixins.py:548-566` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tham số `cached_file` | request | str | không có; id không hợp lệ; id không tồn tại; file tồn tại nhưng thuộc phiên khác / không có nội dung; file hợp lệ của phiên |
| tham số `async_id` | request | str | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `cached_file` hợp lệ | Phản hồi tải file |
| `cached_file` có nhưng không hợp lệ | Thông báo lỗi "Export file not found. Please try again."; chuyển hướng tới trang lỗi |
| Có `async_id` | Kết quả kiểm tra tác vụ (U063) |
| Không có cả hai | Bắt đầu tác vụ tải mới |
