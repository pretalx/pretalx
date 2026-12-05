### U273 `_score_prefix`
`common/receivers.py:29-33` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `name` | tham số | str | bắt đầu `score_`; bắt đầu `independent_score_`; khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Bắt đầu `score_` | `"score_"` |
| Bắt đầu `independent_score_` | `"independent_score_"` |
| Còn lại | `None` |
