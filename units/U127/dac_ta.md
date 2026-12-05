### U127 `SubmissionViewSet.get_queryset`
`api/views/submission.py:258-295` · phương thức · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| tham số `expand` | request | — | có / không có `speakers`, `answers`, `speakers.answers` |
| `self.can_change_submissions` | self | bool | có quyền sửa bài; không |
| `cfp.request_availabilities` | cấu hình | bool | True; False |
| cờ `attendee_signup` | cấu hình | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Queryset mặc định của view |
| Có sự kiện | Queryset các bài người dùng được xem, sắp theo mã bài |
| Bật cờ `attendee_signup` | Mỗi bài có thêm thông tin trạng thái đăng ký khán giả |
| Có quyền sửa bài | Nạp kèm review, người review được gán, lời mời |
| Mở rộng `speakers`, có quyền sửa bài, CfP thu thập lịch rảnh | Nạp kèm lịch rảnh của diễn giả |
