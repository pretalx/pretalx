### U181 `FeedbackViewSet.get_queryset`
`api/views/feedback.py:72-91` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| `self.event` | self | `Event` | — |
| tham số `expand` | request | danh sách trường | rỗng; có `submission`; có `speaker`; có `submission.track` / `submission.submission_type` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Người dùng vô danh | Queryset rỗng |
| Còn lại | Queryset phản hồi của các bài thuộc sự kiện. Tập bản ghi không phụ thuộc `expand`; `expand` chỉ quyết định dữ liệu liên quan được nạp kèm (bài, loại bài, track, người dùng và ảnh của diễn giả) |
