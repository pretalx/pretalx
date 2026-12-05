### U028 `get_talk_warnings`
`schedule/domain/warnings.py:20-135` · hàm · CC 18

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `talk` | tham số | `TalkSlot` | đủ giờ, bài, phòng; thiếu một trong số đó |
| `schedule` dùng lịch rảnh phòng | tham số | bool | True; False |
| lịch rảnh phòng (`room_avails` hoặc của phòng) | tham số / DB | list | rỗng; có khoảng bao slot; không khoảng nào bao slot |
| trùng phòng (`room_overlap_ids` hoặc truy vấn) | tham số / DB | — | trùng; không |
| `with_speakers` | tham số | bool | True (mặc định); False |
| lịch rảnh mỗi diễn giả | DB | list | rỗng; bao slot; không bao slot |
| trùng lịch mỗi diễn giả (`speaker_overlaps_by_talk` hoặc truy vấn) | tham số / DB | — | trùng; không |

**Output**: list cảnh báo `{type, message, url[, speaker]}`

| Điều kiện | Kết quả |
|---|---|
| Thiếu giờ, bài hoặc phòng | `[]` |
| Luôn luôn | Gồm cảnh báo sức chứa đăng ký (U145) |
| Dùng lịch rảnh phòng, phòng có lịch rảnh không bao slot | `room`: "Room "<tên>" is not available at the scheduled time." |
| Có slot khác cùng phòng chồng giờ | `room_overlap`: "Another session in the same room overlaps with this one." |
| `with_speakers`, diễn giả có lịch rảnh không bao slot | `speaker`: "<tên> is not available at the scheduled time." |
| Diễn giả có slot khác chồng giờ | `speaker`: "<tên> is scheduled for another session at the same time." |
