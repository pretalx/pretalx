### U054 `UserSettings.post`
`orga/views/person.py:80-128` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | request (POST) | str | `cancel_email_change`; khác |
| form đăng nhập / hồ sơ / token | request | — | được gửi và hợp lệ; được gửi nhưng không hợp lệ; không gửi |
| người dùng là ban tổ chức | DB | bool | — |
| `tokenupgrade`, `revoke` | request (POST) | id token | không có; token của người dùng; id lạ |

**Output** (xét lần lượt, nhánh đầu tiên khớp được thực hiện)

| Điều kiện | Kết quả |
|---|---|
| `cancel_email_change` | Hủy yêu cầu đổi email; thông báo đã hủy; chuyển hướng |
| Form đăng nhập hợp lệ | Lưu; "saved"; nếu đổi email thì báo đã gửi email xác nhận; chuyển hướng |
| Form hồ sơ hợp lệ | Lưu; "saved"; ghi nhật ký `pretalx.user.profile.update`; chuyển hướng |
| Form token hợp lệ và là ban tổ chức | Tạo token; hiển thị token một lần; ghi nhật ký `pretalx.user.token.create`; chuyển hướng |
| `tokenupgrade` có giá trị | Nếu là token của người dùng: nâng cấp, "The API token has been upgraded."; luôn chuyển hướng |
| `revoke` có giá trị | Nếu là token của người dùng: thu hồi, "The API token was revoked."; luôn chuyển hướng |
| Không nhánh nào khớp | Thông báo lỗi lưu; hiển thị lại trang |
