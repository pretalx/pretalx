### U365 `SpeakerTable.value_has_arrived`
`orga/tables/speaker.py:285-288` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.accepted_submission_count` | DB | int | 0 / `None`; ≥ 1 |
| `record.has_arrived` | DB | bool | True; False |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có bài được chấp nhận | `None` |
| Còn lại | `has_arrived` |
