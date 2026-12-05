### U396 `CfP.tag_limits`
`submission/models/cfp.py:207-210` · thuộc tính · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cấu hình trường `tags` | DB | dict hoặc thiếu | thiếu / rỗng (dùng mặc định); có `min` / `max` |

**Output**: `(min, max)`, mỗi phần có thể `None`

| Điều kiện | Kết quả |
|---|---|
| Có cấu hình | `min`, `max` của cấu hình |
| Không | `min`, `max` của cấu hình mặc định |
