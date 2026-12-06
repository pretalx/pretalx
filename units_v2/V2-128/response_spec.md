# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-128` (`draw_schedule_list`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/ascii.py`

Dưới đây là đặc tả Input / Output của unit `draw_schedule_list` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-128 `draw_schedule_list`
`agenda/views/ascii.py:14-38` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | `list[dict]` | Danh sách các ngày trong lịch; mỗi phần tử gồm `start` (`date`/`datetime`) và `rooms` (`list[dict]`, mỗi phòng có thể có key `talks`: danh sách đối tượng talk với `start`, `room.name`, `submission` hoặc `description`). Có thể rỗng hoặc chứa ngày không có talk. |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `data` rỗng hoặc mọi ngày đều không có talk | Chuỗi rỗng `""` |
| Ngày có ít nhất 1 talk | Nối tiêu đề ngày `\n\033[33mYYYY-MM-DD\033[0m\n` và các dòng talk sắp xếp tăng dần theo `talk.start` |
| Talk có `submission` và có `display_speaker_names` | `* \033[33mHH:MM\033[0m <title>, <speakers> (<locale>); in <room>\n` (đã loại bỏ ký tự điều khiển) |
| Talk có `submission` nhưng `display_speaker_names` rỗng | Dùng nhãn dịch `"No speakers"` thay cho tên diễn giả |
| Talk không có `submission` (`None`) | `* \033[33mHH:MM\033[0m <description> in <room>\n` (đã loại bỏ ký tự điều khiển) |
