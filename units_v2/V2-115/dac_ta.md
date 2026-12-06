### V2-115 `assert_rendered`
`mail/domain/render.py:24-42` · hàm · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `subject`, `text` | tham số | chuỗi | `FormattedString`; `SafeString`; kiểu khác (kể cả `None`, str thường) |
| `text_html` | tham số | chuỗi hoặc `None` | `None`; `FormattedString` / `SafeString`; kiểu khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `subject` hoặc `text` sai kiểu | `TypeError` "Mail <tên> must be a FormattedString or SafeString, got <kiểu>." |
| `text_html` sai kiểu (khác `None`) | `TypeError` "Mail text_html must be a FormattedString or SafeString or None, got <kiểu>." |
| Còn lại | Không lỗi |
