### U318 `ScheduleViewSet.release`
`api/views/schedule.py:158-198` · phương thức (action) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.data` | request | dict `{version, comment}` | hợp lệ; không hợp lệ (ví dụ thiếu tên phiên bản) |
| lịch đang soạn | DB | `Schedule` | — |
| tên phiên bản | tham số | str | chưa từng phát hành; đã phát hành |
| `request.user` | request | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Dữ liệu không hợp lệ | HTTP 400 với lỗi theo trường |
| Phiên bản đã được phát hành | HTTP 400, lỗi `version`: "This schedule version was already released." |
| Còn lại | HTTP 201, dữ liệu của lịch vừa phát hành. Lịch đang soạn được đóng băng thành phiên bản mới, tạo lịch đang soạn mới; không gửi thư cho diễn giả |
