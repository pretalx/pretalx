### U043 `FrabJsonExporter._get_data`
`schedule/interfaces/exporters.py:199-313` · phương thức · CC 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện, lịch, metadata | self | — | — |
| phòng xuất | self | list | mô tả rỗng; có |
| dữ liệu theo ngày | self (U014) | list | — |
| mỗi bài | DB | `Submission` | có / không có ảnh; có / không có track |
| mỗi diễn giả | DB | — | có / không có ảnh; CfP có / không yêu cầu ảnh |
| tài nguyên công khai | DB | list | có link; tệp |

**Output**: dict định dạng Frab

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `url`, `version`, `base_url`, `conference` (mã, tên, ngày đầu / cuối, số ngày, khung "00:05", múi giờ, màu, `rooms`, `tracks`, `days`) |
| Phòng | `{name, slug, guid, description (rỗng → None), capacity}` |
| Ngày | `{index, date, day_start, day_end, rooms: {tên phòng: [bài]}}` |
| Bài | `{guid, code, id, logo, date, start, end, duration, room, slug, url, title, subtitle: "", track, type, language, abstract, description, recording_license: "", do_not_record, persons, links, feedback_url, origin_url, attachments}` |
| — Không có ảnh / track | `logo` / `track` = `None` |
| Diễn giả | `{code, name, avatar, biography, public_name, guid, url}`; `avatar` chỉ có khi diễn giả có ảnh và CfP yêu cầu ảnh, còn lại `None` |
| Tài nguyên có link | Vào `links` |
| Tài nguyên là tệp | Vào `attachments` |
