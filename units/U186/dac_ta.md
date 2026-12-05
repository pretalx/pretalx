### U186 `PretalxTable._validate_ordering`
`common/tables/table.py:422-433` · phương thức · CC 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ordering` | tham số | list chuỗi hoặc rỗng | `None` / `[]`; trường sắp xếp được; không sắp xếp được; trùng cột (kể cả `x` và `-x`) |
| cột sắp xếp được | self | tập tên | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `ordering` rỗng | Trả nguyên giá trị (`None` hoặc `[]`) |
| Còn ít nhất một trường hợp lệ | List các trường hợp lệ, mỗi cột chỉ giữ lần xuất hiện đầu |
| Không trường nào hợp lệ | `None` |
