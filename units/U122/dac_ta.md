### U122 `serialize_slot`
`orga/views/schedule.py:243-277` · hàm · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slot` | tham số | `TalkSlot` | không có bài (giờ nghỉ); có bài |
| bài | DB | `Submission` | có / không có track; có / không có thời lượng |
| phòng, giờ bắt đầu / kết thúc | DB | — | có; rỗng |
| `warnings` | tham số | list hoặc `None` | — |

**Output**: dict

| Điều kiện | Kết quả |
|---|---|
| Không có bài | Dữ liệu giờ nghỉ của slot |
| Có bài | Dữ liệu giờ nghỉ, ghi đè / bổ sung: `id`, `title`, `speakers` (tên theo thứ tự), `submission_type`, `track` (`{name, color}` hoặc `None`), `state`, `description`, `abstract`, `notes`, `duration` (của bài, không có thì mặc định của loại bài), `content_locale`, `do_not_record`, `room` (id hoặc `None`), `start`/`end` (ISO theo giờ địa phương hoặc `None`), `url`, `warnings` (hoặc `[]`) |
