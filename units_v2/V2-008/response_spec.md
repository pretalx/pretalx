# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-008` (`ScheduleData.data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/schedule/interfaces/exporters.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleData.data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-008 `ScheduleData.data`
`schedule/interfaces/exporters.py:64-147` · thuộc tính (cached) · V(G) 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `with_accepted` | self | bool | True (mọi slot); False (chỉ slot hiển thị) |
| `talks_filter` | self | `Q` hoặc `None` | — |
| `with_breaks` | self | bool | True; False |
| `with_resources`, `with_tags`, tính năng `attendee_signup` | self / DB | bool | (chỉ ảnh hưởng dữ liệu nạp kèm) |
| khoảng ngày sự kiện | DB | — | 1 ngày; nhiều ngày |
| mỗi slot | DB | `TalkSlot` | thiếu giờ / phòng; giờ nghỉ; bài; bắt đầu trước 3 giờ sáng (ngày đầu / ngày khác); ngoài khoảng ngày |
| phòng | DB | — | có / không có vị trí |

**Output**: danh sách ngày `{index, start, end, first_start, last_end, rooms}`

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Một mục cho mỗi ngày của sự kiện; `start` = giờ bắt đầu ngày, `end` = 1 phút trước giờ bắt đầu ngày hôm sau |
| Slot thiếu giờ hoặc phòng | Bỏ qua |
| Giờ nghỉ, không `with_breaks` | Bỏ qua |
| Bắt đầu trước 3 giờ sáng, không phải ngày đầu | Tính vào ngày hôm trước |
| Ngày không thuộc sự kiện | Bỏ qua |
| Còn lại | Thêm vào phòng của ngày (phòng mới gồm id, guid, tên, mô tả, vị trí); cập nhật `first_start` sớm nhất, `last_end` muộn nhất |
| `rooms` | Danh sách phòng sắp theo vị trí, không có vị trí thì theo id |
