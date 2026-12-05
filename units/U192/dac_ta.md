### U192 `shred_user`
`person/domain/user.py:104-131` · hàm · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | — |
| bài người dùng là diễn giả (kể cả đã ẩn) | DB | — | có; không |
| nhóm của người dùng | DB | — | có; không |
| câu trả lời của người dùng (tư cách diễn giả / thuộc bài của họ) | DB | — | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có bất kỳ bài / nhóm / câu trả lời nào | `UserDeletionError` (đề nghị vô hiệu hóa thay vì xóa) |
| Còn lại | Xóa nhật ký về người dùng; bỏ liên kết người thực hiện ở nhật ký do họ tạo; xóa file; xóa từng câu trả lời review của họ; xóa phản hồi; gửi tín hiệu xóa; xóa tài khoản |
