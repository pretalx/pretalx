# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-373` (`get_full_notifications`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/notifications.py`

Dưới đây là đặc tả Input / Output của unit `get_full_notifications` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-373 `get_full_notifications`
`schedule/domain/notifications.py:37-48` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số | `SpeakerProfile` hoặc `None` | `None`; có |
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | không có; có |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Không có lịch hiện tại hoặc không có diễn giả | `{"create": [], "update": []}` |
| Còn lại | `{"create": slot của lịch hiện tại có diễn giả này, "update": []}` |
