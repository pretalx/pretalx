### U377 `BulkReview._build_row`
`orga/views/review.py:300-308` · phương thức · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission`, `form` | tham số | — | — |
| `state` | tham số | str | `"initial"` (mặc định); `"saved"`; `"error"` |
| `self.categories` | self | list hạng mục điểm | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `{submission, form, score_fields: [trường điểm theo từng hạng mục], state}` |
