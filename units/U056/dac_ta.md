### U056 `calculate_schedule_changes`
`schedule/domain/changes.py:166-243` · hàm · CC 14

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `schedule` | tham số | `Schedule` | có / không có lịch trước |
| slot (bài, phòng, giờ) lịch cũ / mới | DB | — | giống nhau; chỉ ở lịch cũ; chỉ ở lịch mới |
| bài | DB | — | chỉ ở lịch cũ; chỉ ở lịch mới; ở cả hai |

**Output**: dict `{count, action, new_talks, canceled_talks, moved_talks}`

| Điều kiện | Kết quả |
|---|---|
| Không có lịch trước | `action = "create"`, các danh sách rỗng, `count = 0` |
| Còn lại | `action = "update"` |
| — Bài chỉ ở lịch cũ | Các slot của bài vào `canceled_talks` |
| — Bài chỉ ở lịch mới | Các slot của bài vào `new_talks` |
| — Bài ở cả hai, có slot khác nhau | Phân loại theo U057 |
| — Slot giống hệt | Không thay đổi |
| — `count` | Tổng độ dài ba danh sách |
