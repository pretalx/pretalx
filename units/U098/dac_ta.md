### U098 `QuestionView.base_search_url`
`orga/views/cfp.py:361-381` · thuộc tính (cached) · CC 11

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.object` | self | `Question` hoặc rỗng | rỗng; đối tượng `reviewer`; `submission`; `speaker` |
| `role` | request (GET) | str | `accepted`; `confirmed`; khác / rỗng |
| `track`, `submission_type` | request (GET) | str | rỗng; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có câu hỏi hoặc câu hỏi cho người review | `None` |
| Câu hỏi về bài | `"<URL bài>?"` + (`role=accepted` → `state=accepted&state=confirmed&`; `role=confirmed` → `state=confirmed&`) + `track=<…>&` nếu có + `submission_type=<…>&` nếu có + `question_<id>=` |
| Câu hỏi về diễn giả | `"<URL diễn giả>?question_<id>="` |
