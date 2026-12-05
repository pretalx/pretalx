### U250 `Anonymise.form_valid`
`orga/views/submission.py:888-897` · phương thức · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| bài đã ẩn danh | DB | bool | True; False |
| `action` | request (POST) | str | `next`; khác / thiếu (`save`) |
| bài tiếp theo chưa ẩn danh | DB | `Submission` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Lưu form; thông báo "The anonymisation has been updated." (đã ẩn danh) hoặc "This proposal is now marked as anonymised." (chưa) |
| `next` và có bài tiếp theo | Chuyển hướng tới trang ẩn danh của bài tiếp theo |
| Còn lại | Chuyển hướng tới trang ẩn danh của bài hiện tại |
