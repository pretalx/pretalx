### U117 `EventMiddleware._select_locale`
`common/middleware/event.py:269-294` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.event` | request | `Event` hoặc rỗng | có (dùng ngôn ngữ và múi giờ của sự kiện); không |
| ngôn ngữ theo tham số `lang`, người dùng, cookie, trình duyệt, sự kiện | request / DB | str hoặc rỗng | mỗi nguồn có / không có ngôn ngữ hợp lệ |
| `LANGUAGE_CODE`, `LANGUAGES_INFORMATION`, `TIME_ZONE` | cấu hình | — | — |
| người dùng | request | `User` | đã đăng nhập; ẩn danh |
| tên múi giờ | DB / cấu hình | str | hợp lệ; không tồn tại |

**Output** (tác dụng lên request)

| Điều kiện | Kết quả |
|---|---|
| Có sự kiện | Ngôn ngữ hỗ trợ = ngôn ngữ của sự kiện; ngược lại = mọi ngôn ngữ hệ thống |
| Luôn luôn | Kích hoạt ngôn ngữ của nguồn đầu tiên có kết quả theo thứ tự: `lang` → người dùng → cookie → trình duyệt → sự kiện → `LANGUAGE_CODE`; `request.LANGUAGE_CODE` = ngôn ngữ đang kích hoạt |
| Có sự kiện | Múi giờ = múi giờ sự kiện |
| Không có sự kiện, người dùng đã đăng nhập | Múi giờ = múi giờ người dùng |
| Còn lại | Múi giờ = `TIME_ZONE` |
| Múi giờ hợp lệ | Kích hoạt múi giờ; `request.timezone` = tên múi giờ |
| Múi giờ không tồn tại | Bỏ qua lỗi; không đặt `request.timezone`, giữ múi giờ đang kích hoạt |
