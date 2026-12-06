# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-127` (`are_featured_submissions_visible`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/rules.py`

Dưới đây là đặc tả Input / Output của unit `are_featured_submissions_visible` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-127 `are_featured_submissions_visible`
`agenda/rules.py:12-18` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | đối tượng người dùng | người dùng truyền tới `is_agenda_visible(user, event)` |
| `event.is_public` | thuộc tính `event` | `bool` | `True` (sự kiện công khai); `False` (sự kiện không công khai) |
| `event.get_feature_flag("show_featured")` | thuộc tính/phương thức `event` | `str \| None` | `"never"`, `"always"`, hoặc giá trị khác (vd `"pre_schedule"`, `None`) |
| `event.current_schedule` | thuộc tính `event` | đối tượng lịch \| `None` | có lịch hiện hành (truthy) hoặc `None` (falsy) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not event.is_public` hoặc `show_featured == "never"` | `False` |
| `event.is_public` và `show_featured == "always"` | `True` |
| `event.is_public` và `show_featured` khác `"never"`/`"always"`, khi `not is_agenda_visible(user, event)` hoặc `not event.current_schedule` | `True` |
| `event.is_public` và `show_featured` khác `"never"`/`"always"`, khi `is_agenda_visible(user, event)` và `event.current_schedule` truthy | `False` |
