### U175 `build_slot_vevent`
`schedule/domain/ical.py:25-51` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `slot` | tham số | `TalkSlot` | đủ giờ bắt đầu, giờ kết thúc, phòng, bài; thiếu một trong số đó |
| `calendar` | tham số | `icalendar.Calendar` | — |
| `creation_time` | tham số | datetime hoặc `None` | `None` (bây giờ, UTC); có |
| `netloc` | tham số | str hoặc `None` | `None` (theo sự kiện); có |

**Output**: `None`; `calendar` có thêm VEVENT

| Điều kiện | Kết quả |
|---|---|
| Slot thiếu thông tin | Không thêm gì |
| Còn lại | VEVENT: `summary` "<tiêu đề> - <tên diễn giả>", `dtstamp`, `location` tên phòng, `uid` `pretalx-<slug>-<mã><hậu tố slot>@<netloc>`, `dtstart` / `dtend` giờ địa phương, `description` tóm tắt, `url` trang công khai; chuỗi đã bỏ ký tự điều khiển |
