### U025 `missing_questions_for_speaker`
`submission/domain/queries/question.py:137-182` · hàm · CC 19

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `speaker` | tham số | `SpeakerProfile` | có / không có bài trong `submissions` |
| `submissions` | tham số | QuerySet | — |
| `questions` | tham số | list | câu hỏi bài; câu hỏi diễn giả; đích khác |
| áp dụng của câu hỏi | DB | — | áp dụng / không cho bài (theo loại, track…) |
| câu trả lời | DB | — | không có; có nhưng chưa trả lời; đã trả lời |

**Output**: list câu hỏi còn thiếu (mỗi câu tối đa một lần)

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi bài: có ít nhất một bài áp dụng mà thiếu / chưa trả lời | Có trong kết quả |
| Câu hỏi diễn giả áp dụng cho ít nhất một bài, diễn giả thiếu / chưa trả lời | Có trong kết quả |
| Còn lại (kể cả diễn giả không có bài) | Không có |
