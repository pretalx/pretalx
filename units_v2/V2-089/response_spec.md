# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-089` (`TalkUpdate.patch`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `TalkUpdate.patch` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-089 `TalkUpdate.patch`
`orga/views/schedule.py:385-415` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `start` | JSON | str ISO hoặc thiếu | thiếu; có |
| `room` | JSON | id hoặc thiếu | thiếu (dùng phòng hiện tại); phòng hiển thị; phòng không hợp lệ |
| `end`, `duration` | JSON | — | thiếu; có |
| `title` | JSON | str | rỗng; có |
| slot | DB | `TalkSlot` | có bài; giờ nghỉ |
| yêu cầu lịch rảnh của CfP | DB | bool | — |

**Output**: `JsonResponse`

| Điều kiện | Kết quả |
|---|---|
| Có `start`, không có phòng hợp lệ | 400 `{"error": "Room unavailable."}` |
| Có `start` | Dời slot tới giờ / phòng mới |
| — Giờ nghỉ có `title` khác rỗng | Cập nhật mô tả |
| Không có `start` | Gỡ slot khỏi lịch |
| Luôn luôn (khi không lỗi) | Đưa tác vụ cập nhật thay đổi lịch vào hàng đợi; trả dữ liệu slot (U122) kèm cảnh báo (có xét lịch rảnh diễn giả nếu CfP yêu cầu) |
