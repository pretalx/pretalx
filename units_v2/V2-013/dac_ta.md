### V2-013 `TalkSlotViewSet.get_queryset`
`api/views/schedule.py:312-379` · phương thức · V(G) 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.event` | self | `Event` hoặc `None` | có; không |
| `self.is_orga` | self | bool | người dùng là ban tổ chức; không |
| `self.action` | self | str | `"list"`; hành động khác |
| tham số `expand` | request | danh sách trường | rỗng; có `submission` hoặc `submission.*`; có `submission.track` / `submission.submission_type` |
| tham số lọc | request | — | có ít nhất một tham số lọc; không có |
| lịch hiện tại | DB | `Schedule` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có sự kiện | Queryset mặc định của view |
| Ban tổ chức | Tập gốc là mọi slot của mọi lịch thuộc sự kiện |
| Không phải ban tổ chức | Tập gốc là các slot công khai |
| Hành động `list`, không có tham số lọc nào | Chỉ giữ slot thuộc lịch hiện tại (không có lịch hiện tại thì rỗng) |
| Hành động `list` có tham số lọc, hoặc hành động khác | Giữ nguyên tập gốc |
| Có `expand` | Nạp kèm bài, diễn giả, tag, tài nguyên, track, loại bài; tập bản ghi không đổi |
