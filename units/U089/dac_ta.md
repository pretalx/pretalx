### U089 `EventMiddleware._handle_domain`
`common/middleware/event.py:186-228` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tên URL | tham số `url` | str | thuộc danh sách cho phép mọi tên miền; khác |
| đường dẫn | request | str | bắt đầu `/api/`; bắt đầu `/orga`; khác |
| `host`, `port` của request | request | str | trùng tên miền / cổng mặc định (`SITE_NETLOC`); khác; là host cục bộ |
| `DEBUG` | cấu hình | bool | True; False |
| `request.event` | request | `Event` hoặc rỗng | có; không |
| sự kiện gắn với tên miền riêng | DB | queryset | rỗng; có sự kiện công khai; chỉ có sự kiện không công khai |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Tên URL cho phép mọi tên miền, hoặc đường dẫn `/api/` | `None` (cho đi tiếp) |
| Luôn luôn (khi qua dòng trên) | `request.uses_custom_domain` = True khi không ở tên miền mặc định, không DEBUG và không phải host cục bộ; ngược lại False |
| Có sự kiện | Kết quả của `_handle_event_domain` |
| Không có sự kiện, không dùng tên miền riêng | `None` |
| Tên miền riêng, đường dẫn `/orga` | Chuyển hướng tới cùng đường dẫn trên `SITE_URL` |
| Tên miền riêng có sự kiện công khai | Gắn `request.custom_domain_events`; chuyển hướng tới trang chính của sự kiện công khai đầu tiên |
| Tên miền riêng có sự kiện nhưng không công khai | Gắn `request.custom_domain_events`; `None` |
| Tên miền riêng không khớp sự kiện nào | `DisallowedHost("Unknown host: <host>")` |
