### U239 `GenericVerifyView.render_result`
`common/views/verification.py:131-138` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` hoặc rỗng | có; rỗng |
| `kind` | tham số | str | `KIND_CHANGE` (đổi email); khác |
| `error` | tham số | str hoặc rỗng | có lỗi; không |

**Output**: trang kết quả với ngữ cảnh `error`, `kind`, `target_email`

| Điều kiện | Kết quả |
|---|---|
| Không có người dùng, hoặc có lỗi | `target_email` = `None` |
| Đổi email | `target_email` = email đang chờ xác nhận |
| Khác | `target_email` = email hiện tại |
