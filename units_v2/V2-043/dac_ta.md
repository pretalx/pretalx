### V2-043 `SpeakerOrgaSerializer.__init__`
`api/serializers/speaker.py:115-124` · phương thức (khởi tạo) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self (context) | `Event` hoặc `None` | có; không |
| `self.fields` | self | dict trường | có / không có `avatar`, `availabilities` |
| `cfp.request_avatar`, `cfp.require_avatar` | cấu hình | bool | không thu thập; thu thập tùy chọn; bắt buộc |
| `cfp.request_availabilities`, `cfp.require_availabilities` | cấu hình | bool | tương tự |

**Output** (thay đổi tập trường của serializer, xét riêng từng trường `avatar` và `availabilities`)

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện, hoặc serializer không có trường đó | Không thay đổi |
| CfP không thu thập trường đó | Trường bị xóa khỏi serializer |
| CfP bắt buộc trường đó | Trường được đặt `required = True` |
| CfP thu thập nhưng không bắt buộc | Giữ nguyên |
