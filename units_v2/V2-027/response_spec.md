# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-027` (`compute_signup_warnings`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/domain/warnings.py`

Dưới đây là đặc tả Input / Output của unit `compute_signup_warnings` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-027 `compute_signup_warnings`
`schedule/domain/warnings.py:353-449` · hàm · V(G) 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule.talks` (nhóm `no_capacity_slots`) | tham số `schedule` | QuerySet[TalkSlot] | rỗng hoặc danh sách slot yêu cầu đăng ký nhưng cả `submission.attendee_signup_capacity` và `room.capacity` đều `None` |
| `schedule.talks` (nhóm `scheduled_slots`) | tham số `schedule` | QuerySet[TalkSlot] | rỗng hoặc danh sách slot yêu cầu đăng ký có `room.capacity` (int), `submission.attendee_signup_capacity` (`int`/`None`), `_annotated_confirmed_signup_count` (int) |
| `schedule.previous_schedule` | tham số `schedule` | Schedule / `None` | `None` hoặc lịch trước đó có `scheduled_talks` (tập `submission_id` trước đó so với tập `submission_id` hiện tại xác định `dropped_ids`, và các submission bị loại có số đăng ký > 0 hay = 0) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn trả về `dict` gồm 4 khóa | `signup_room_too_large`, `signup_no_capacity`, `signup_overfull`, `signup_dropped_with_attendees` |
| Có slot trong `no_capacity_slots` | Thêm `{"submission": slot.submission, "slot": slot}` vào `signup_no_capacity` |
| Slot có `room_capacity > current_capacity` (với `current_capacity = explicit_capacity` nếu khác `None`, ngược lại `room_capacity`) | Thêm `{"submission", "slot", "room_capacity", "current_capacity"}` vào `signup_room_too_large` |
| Slot có `signup_count > room_capacity` | Thêm `{"submission", "slot", "room_capacity", "signup_count"}` vào `signup_overfull` |
| `previous_schedule` khác `None`, có `dropped_ids`, và có submission bị loại có `_annotated_confirmed_signup_count > 0` | Thêm `{"submission": submission, "signup_count": signup_count}` vào `signup_dropped_with_attendees` |
