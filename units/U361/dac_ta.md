### U361 `SubmitterAccessCodeTable.render_maximum_uses`
`orga/tables/cfp.py:77-78` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record.maximum_uses` | DB | int hoặc `None` | `None`; 0; ≥ 1 |

**Output**

| Điều kiện | Kết quả |
|---|---|
| ≥ 1 | Số đó |
| `None` hoặc 0 | `"∞"` |
