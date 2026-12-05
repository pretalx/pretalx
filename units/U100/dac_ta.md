### U100 `get_all_talk_warnings`
`schedule/domain/warnings.py:171-236` · hàm · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | không / có slot có bài, giờ, phòng |
| `filter_updated` | tham số | datetime hoặc `None` | `None` (quét toàn bộ); có (chỉ slot cập nhật từ thời điểm đó) |
| tính năng `attendee_signup` | DB | bool | — |
| CfP yêu cầu lịch rảnh | DB | bool | — |

**Output**: dict `{slot: [cảnh báo]}`

| Điều kiện | Kết quả |
|---|---|
| Không có slot cần xét | `{}` |
| Còn lại | Mỗi slot cần xét có cảnh báo (theo U028) thì có mặt; slot không cảnh báo thì không |
| — Quét toàn bộ | Phát hiện chồng giờ cả với giờ nghỉ |
| — Có `filter_updated` | Phát hiện chồng giờ của các slot đã cập nhật với mọi slot khác trong lịch |
| — CfP yêu cầu lịch rảnh | Có xét lịch rảnh diễn giả |
