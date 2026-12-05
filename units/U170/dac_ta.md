### U170 `EventLive.post`
`orga/views/event.py:228-253` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `action` | request (POST) | str | `activate`; khác |
| sự kiện công khai | DB | bool | True; False |
| kết quả kích hoạt | — | — | có lỗi; thành công (kèm thông báo phụ) |

**Output**: chuyển hướng tới trang quản trị sự kiện, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| `activate`, đã công khai | "This event was already live." |
| `activate`, chưa công khai, kích hoạt lỗi | Thông báo lỗi (các lỗi render Markdown); sự kiện vẫn ẩn |
| `activate`, chưa công khai, thành công | Sự kiện công khai; "This event is now public." + các thông báo phụ |
| Khác, đang ẩn | "This event was already hidden." |
| Khác, đang công khai | Ẩn sự kiện; "This event is now hidden." |
