### U055 `ReviewDashboard.post`
`orga/views/review.py:142-212` · phương thức · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các khóa POST | request | dict | `s-<mã>` = `accept` / `reject`; khóa / giá trị khác |
| bài theo mã | DB | — | ở trạng thái `SUBMITTED`; không tìm thấy / trạng thái khác |
| quyền trên bài | DB | bool | có; không |
| chế độ chờ (`pending`) | request | bool | True; False |
| diễn giả của bài | DB | — | có / không có tài khoản |

**Output**: trang bảng review, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| Khóa / giá trị không hợp lệ | Bỏ qua |
| Bài không tìm thấy hoặc không có quyền | Đếm lỗi |
| Chế độ chờ | Đặt trạng thái chờ (chấp nhận / từ chối) cho bài |
| Không chế độ chờ | Đổi trạng thái bài ngay (do ban tổ chức) |
| — Có diễn giả không có tài khoản | Cảnh báo "The following speakers have no account and were not emailed automatically: <tên>" |
| Có ≥ 1 bài đổi | "Success! <a> proposals were accepted, <r> proposals were rejected." (+ "We were unable to change the state of <e> proposals." nếu có lỗi) |
| Không bài nào đổi | Lỗi "We were unable to change the state of all <e> proposals." |
