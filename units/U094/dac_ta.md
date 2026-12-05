### U094 `shortlink_view`
`common/views/shortlink.py:17-46` · hàm (view) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `code` | tham số (URL) | str | mã bài nộp; mã hồ sơ diễn giả; mã người dùng; không khớp |
| quyền của người dùng hiện tại | DB | — | quyền ban tổ chức xem bài; xem bài công khai; quản trị người dùng; xem hồ sơ (ban tổ chức / công khai); là chủ hồ sơ; không có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bài nộp + quyền ban tổ chức | Chuyển tới trang bài phía ban tổ chức |
| Bài nộp + quyền xem công khai | Chuyển tới trang công khai của bài |
| Hồ sơ diễn giả (mới nhất trước) + quyền quản trị tài khoản của hồ sơ | Chuyển tới trang quản trị người dùng |
| Hồ sơ + quyền ban tổ chức xem hồ sơ | Chuyển tới trang hồ sơ phía ban tổ chức |
| Hồ sơ của chính người dùng | Chuyển tới trang người dùng của sự kiện |
| Hồ sơ + quyền xem công khai | Chuyển tới trang công khai của diễn giả |
| Mã người dùng + quyền quản trị | Chuyển tới trang quản trị người dùng |
| Còn lại | `Http404` |
