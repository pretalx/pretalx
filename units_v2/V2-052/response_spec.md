# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-052` (`Command.build_event`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/management/commands/create_test_event.py`

Dưới đây là đặc tả Input / Output của unit `Command.build_event` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-052 `Command.build_event`
`common/management/commands/create_test_event.py:54-132` · phương thức · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `end_stage` | tham số | `str` | `"cfp"` (+35 ngày, `state="open"`); `"review"` (+25 ngày, `state="closed"`); `"over"` (-10 ngày, `state="closed"`); `"schedule"` hoặc giá trị khác (-1 ngày, `state="closed"`) |
| `slug` | tham số | `str` | mã định danh sự kiện (dùng cho `slug` sự kiện và `f"{slug}org"` của organiser) |
| `User.objects.filter(is_administrator=True)` | trạng thái CSDL | `QuerySet[User]` | rỗng (0 admin); có ≥ 1 admin |
| `self.fake` | trạng thái `self` | `Faker` | sinh `bs`, `catch_phrase`, `user_name`, `hex_color`, `random_int(min=2, max=5)` |
| `settings.DEBUG` | cấu hình | `bool` | `True` (`primary_color=None`), `False` (`primary_color=hex_color()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có administrator nào trong hệ thống | Ghi thông báo lỗi `Please run the "init" command to create an administrator user.` ra `self.stdout` và trả về `None` |
| Có ≥ 1 administrator | Tạo organiser + team (`slug=f"{slug}org"`), tạo event với `date_from`/`date_to` theo `end_stage`, tạo `SubmissionType("Workshop")`, tạo `random_int(2, 5)` `Track`, cập nhật `event.cfp` (`headline`, `text`, `deadline`), đặt `review_max_score=2`, gọi `self.build_room()` 2 lần, gán `self.event = event` và trả về `event` |
