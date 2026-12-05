### U397 `SubmissionType.default_duration_display`
`submission/models/type.py:86-91` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `default_duration` | DB | int hoặc `None` | `None` / 0; > 0 |

**Output**: str

| Điều kiện | Kết quả |
|---|---|
| Không có | `""` |
| Có | "<Nhãn trường>: <thời lượng dễ đọc>" |
