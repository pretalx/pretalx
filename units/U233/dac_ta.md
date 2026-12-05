### U233 `PretalxTable.export_columns`
`common/tables/table.py:240-247` · thuộc tính (cached) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| các cột | self | list | cột có `exclude_from_export`; cột tên `pk` / `actions` / `code`; cột khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | List cột theo thứ tự gốc, bỏ cột bị loại khỏi xuất và cột `pk`, `actions`, `code` |
