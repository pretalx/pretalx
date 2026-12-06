### V2-037 `BulkReview.post`
`orga/views/review.py:341-375` · phương thức · V(G) 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `_submission` | request (POST) | str | mã bài trong danh sách; không có |
| request HTMX | request | bool | có; không |
| review sẵn có của người dùng | DB | `Review` hoặc rỗng | — |
| dữ liệu form | request | — | hợp lệ (có / không thay đổi); không hợp lệ |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy bài, HTMX | 404 |
| Không tìm thấy bài, thường | Thông báo lỗi lưu; chuyển hướng về trang hiện tại |
| Hợp lệ | Lưu nếu có thay đổi |
| — Thường | "saved"; chuyển hướng về trang hiện tại |
| — HTMX | Fragment dòng với trạng thái `saved` |
| Không hợp lệ, thường | Thông báo lỗi; chuyển hướng |
| Không hợp lệ, HTMX | Fragment dòng với trạng thái `error` |
