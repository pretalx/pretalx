### U034 `etag_cache_page`
`common/views/cache.py:87-137` · hàm · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `timeout`, `server_timeout` | tham số | int | `server_timeout` rỗng (dùng `timeout`); có |
| `key_prefix` | tham số | str hoặc hàm | — |
| ETag yêu cầu (`If-None-Match`) | request | str hoặc rỗng | không có; trùng ETag đã lưu; khác |
| khóa cache, ETag đã lưu, phản hồi đã cache | cache | — | có; không |
| phản hồi của `handler` | tham số | `HttpResponse` | nên cache / không nên cache |
| `headers` | tham số | dict | header thêm vào phản hồi |

**Output**: `HttpResponse` (đã gắn header cache theo `timeout` và `headers`)

| Điều kiện | Kết quả |
|---|---|
| ETag yêu cầu trùng ETag đã lưu | 304 Not Modified |
| Có phản hồi đã cache | Phản hồi đã cache |
| Phản hồi mới không nên cache | Phản hồi mới, không có ETag |
| Chưa có ETag (hoặc ETag yêu cầu khác ETag đã lưu) | Tính ETag từ phản hồi mới và lưu vào cache |
| ETag yêu cầu trùng ETag vừa tính | 304 Not Modified |
| Còn lại | Phản hồi mới có header `ETag: "<etag>"` |
