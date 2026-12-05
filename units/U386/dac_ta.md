### U386 `active_schedule_pks`
`schedule/domain/room.py:35-39` · hàm · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| lịch hiện tại của `event` | DB | `Schedule` hoặc `None` | không có; có |

**Output**: list pk

| Điều kiện | Kết quả |
|---|---|
| Có lịch hiện tại | `[pk lịch nháp, pk lịch hiện tại]` |
| Không | `[pk lịch nháp]` |
