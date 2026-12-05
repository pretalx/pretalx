### U177 `validate_slot_within_event`
`schedule/validators/slot.py:8-14` · hàm · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | datetime hoặc `None` | `None`; `< from`; `= from`; trong khoảng; `= to`; `> to` |
| `event` | tham số | `Event` hoặc `None` | `None`; có (`datetime_from` / `datetime_to` có hoặc `None`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` hoặc `event` rỗng | `None` |
| Có `from` và `value < from` | `ValidationError` "Scheduled times cannot be before the event starts." |
| Có `to` và `value > to` | `ValidationError` "Scheduled times cannot be after the event ends." |
| Còn lại (kể cả đúng bằng biên) | `None` |
