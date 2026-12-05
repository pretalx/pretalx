### U236 `times`
`common/templatetags/times.py:10-20` · hàm (filter template) · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | `None`; `1` / `"1"`; `2` / `"2"`; giá trị khác (0, 3, …) |

**Output** (đã dịch)

| Điều kiện | Kết quả |
|---|---|
| `None` | `""` |
| `"1"` | "once" |
| `"2"` | "twice" |
| Còn lại | "<giá trị> times" |
