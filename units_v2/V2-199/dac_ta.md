### V2-199 `reviewer_can_create_tags`
`submission/rules.py:13-21` · predicate · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| giai đoạn review đang hoạt động | DB | — | không có; `can_tag_submissions` = `create_tags`; khác |

**Output**: bool

| Điều kiện | Kết quả |
|---|---|
| Có giai đoạn với `create_tags` | `True` |
| Còn lại | `False` |
