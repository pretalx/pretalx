### U234 `PretalxTable.current_ordering`
`common/tables/table.py:361-371` · thuộc tính · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.order_by` | self | tuple chuỗi | rỗng; có trường tăng dần; có trường `-` giảm dần |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng | `[]` |
| Mỗi trường có `-` | `{"column": tên không có "-", "direction": "desc"}` |
| Mỗi trường không có `-` | `{"column": tên, "direction": "asc"}` |
