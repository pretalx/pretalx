### U086 `ReviewViewSet.get_queryset`
`api/views/review.py:109-161` · phương thức · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không (khi sinh tài liệu API) |
| `request.user` | request | `User` | vô danh; đã đăng nhập |
| bài người dùng được xem | DB | tập `Submission` | — |
| tham số `expand` | request | danh sách trường | rỗng; bắt đầu bằng `submission`; `scores.category`; `submission.speakers`; `submission.track`; `submission.submission_type`; `user`; `submission.tags`; `submission.assigned_reviewers` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện, hoặc người dùng vô danh | Queryset rỗng |
| Còn lại | Queryset review của các bài người dùng được xem trong sự kiện, có kèm điểm, sắp tăng theo `pk`. Tập bản ghi không phụ thuộc `expand`; `expand` chỉ quyết định dữ liệu liên quan được nạp kèm |
