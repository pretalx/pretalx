### U237 `detect_markdown`
`common/text/diff.py:32-36` · hàm · CC 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `text` | tham số | bất kỳ | rỗng / `None`; không phải chuỗi; chuỗi có dấu hiệu Markdown (tiêu đề, danh sách, liên kết, nhấn mạnh, …); chuỗi thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Rỗng hoặc không phải chuỗi | `False` |
| Có ít nhất một dấu hiệu Markdown | `True` |
| Còn lại | `False` |
