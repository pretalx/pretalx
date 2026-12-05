### U297 `SubmissionSpeakersReorder.post`
`orga/views/submission.py:420-431` · phương thức · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `order` | request (POST) | str (id vai trò, cách nhau bởi dấu phẩy) | rỗng / thiếu; hợp lệ; không hợp lệ (gây `ValueError`) |

**Output**: `HttpResponse`

| Điều kiện | Kết quả |
|---|---|
| `order` rỗng | 400 |
| Sắp xếp lỗi (`ValueError`) | 400 |
| Còn lại | Sắp lại thứ tự diễn giả của bài (ghi nhận người thực hiện, phía ban tổ chức); 204 |
