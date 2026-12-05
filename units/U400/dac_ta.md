### U400 `can_view_reviewer_names`
`submission/rules.py:121-129` · predicate · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn review đang hoạt động | DB | — | không có; cho xem tên reviewer; không cho |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giai đoạn cho xem tên | `True` |
| Còn lại | `False` |
