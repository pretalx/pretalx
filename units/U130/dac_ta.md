### U130 `LocaleSet.get`
`cfp/views/locale.py:17-42` · phương thức (view) · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `?locale=` | request (GET) | str | thuộc danh sách ngôn ngữ hệ thống; không thuộc; không có |
| `?next=` | request (GET) | str | URL hợp lệ để quay lại; không có |
| `request.user` | request | `User` | đã đăng nhập; vô danh |
| hồ sơ diễn giả ở sự kiện hiện tại | DB | `SpeakerProfile` hoặc không có | có; không có; request không gắn sự kiện |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Chuyển hướng tới URL `next` (đã bỏ tham số `locale`), mặc định `/` |
| `locale` không hợp lệ hoặc không có | Không lưu gì, không đặt cookie |
| `locale` hợp lệ | Đặt cookie ngôn ngữ = `locale`, thời hạn 10 năm |
| `locale` hợp lệ, người dùng đã đăng nhập | Lưu `locale` vào tài khoản |
| `locale` hợp lệ, đã đăng nhập, có hồ sơ diễn giả ở sự kiện | Lưu thêm `locale` vào hồ sơ diễn giả |
