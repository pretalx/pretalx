### V2-182 `ReviewSubmission.post`
`orga/views/review.py:693-706` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `review_submit` | request (POST) | str | `abstain`; `skip_for_now`; khác / thiếu (`save`) |
| danh sách bỏ qua trong phiên | phiên | list | chưa có; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `abstain` | Tạo review rỗng nếu chưa có; chuyển hướng tới trang tiếp theo |
| `skip_for_now` | Thêm bài vào danh sách `<slug>_ignored_reviews` trong phiên; chuyển hướng tới trang tiếp theo |
| Còn lại | Xử lý lưu review bình thường |
