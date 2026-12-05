### U123 `QuestionAnswerFilter.filter`
`submission/interfaces/filters.py:120-136` · phương thức · CC 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `qs` | tham số | QuerySet | — |
| `value` | tham số | list | giá trị cụ thể; `ANSWERED`; `UNANSWERED`; kết hợp |
| câu hỏi có lựa chọn | self | bool | True; False |

**Output**: QuerySet (hợp các điều kiện)

| Điều kiện | Kết quả |
|---|---|
| Giá trị cụ thể, câu hỏi có lựa chọn | Đối tượng có câu trả lời chọn một trong các lựa chọn |
| Giá trị cụ thể, câu hỏi tự do | Đối tượng có câu trả lời đúng bằng một trong các giá trị |
| `ANSWERED` | Đối tượng có câu trả lời có lựa chọn hoặc nội dung khác rỗng |
| `UNANSWERED` | Đối tượng không có câu trả lời |
| `value` rỗng | Không lọc điều kiện nào thêm |
