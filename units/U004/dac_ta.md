### U004 `build_widget_data`
`schedule/interfaces/widget.py:9-145` · hàm · CC 29

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | — |
| `all_talks` | tham số | bool | False (chỉ slot hiển thị); True (mọi slot) |
| `filter_updated` | tham số | datetime hoặc `None` | `None`; có |
| `all_rooms` | tham số | bool | False; True |
| `include_blockers` | tham số | bool | False (bỏ slot chặn); True |
| tính năng `attendee_signup` | DB | bool | — |
| CfP yêu cầu `do_not_record` / ảnh | DB | bool | — |
| mỗi slot | DB | `TalkSlot` | có / không có phòng; giờ nghỉ; bài có thời lượng hoặc đủ giờ đầu–cuối; bài không có cả hai |
| mỗi diễn giả | DB | — | có / không có ảnh |

**Output**: dict `{talks, version, schedule_id, timezone, event_start, event_end, tracks, tags, rooms, speakers}`

| Điều kiện | Kết quả |
|---|---|
| Bài không có thời lượng và thiếu giờ đầu hoặc cuối | Không đưa vào `talks` |
| Bài | `talks` có `{code, id, title, abstract, speakers (mã), track, start, end, room, duration, updated, content_locale, content_lang, tags}` |
| — `all_talks` | Thêm `state` |
| — CfP yêu cầu `do_not_record` | Thêm `do_not_record` |
| — Bật `attendee_signup` | Thêm `signup_status` |
| Giờ nghỉ / slot khác | `talks` có `{id, title (mô tả), start, end, room, slot_type}` |
| `tracks` | Track của các bài đưa vào (bỏ `None`), sắp theo vị trí: `{id, name, description, color}` |
| `tags` | Tag công khai của các bài, sắp theo tên không phân biệt hoa thường: `{id, name, color}` |
| `rooms` | Phòng có slot (mọi phòng của lịch nếu `all_rooms`), theo thứ tự phòng của lịch: `{id, name, description}` |
| `speakers` | Diễn giả của các bài: `{code, name, avatar, avatar_thumbnail_default, avatar_thumbnail_tiny}`; ảnh chỉ có khi CfP yêu cầu ảnh (thumbnail chỉ khi có ảnh), còn lại `None` |
