### V2-376 `Schedule.previous_schedule`
`schedule/models/schedule.py:113-118` · thuộc tính (cached) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.published` | self | datetime hoặc `None` | `None` (lịch nháp); có |
| các lịch khác của sự kiện | DB | list | rỗng; có (phát hành trước / sau) |

**Output**: `Schedule` hoặc `None`

| Điều kiện | Kết quả |
|---|---|
| Lịch đã phát hành | Lịch khác phát hành trước nó, mới nhất |
| Lịch nháp | Lịch khác phát hành mới nhất |
| Không có lịch phù hợp | `None` |
