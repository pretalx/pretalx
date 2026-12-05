### U110 `QuestionOrgaForm.clean_options`
`submission/interfaces/forms/question.py:463-482` · phương thức · CC 10

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| tệp `options` | form | file hoặc rỗng | không có; không đọc được / không phải UTF-8; JSON list các object; JSON không phải list; JSON list có phần tử không phải object; văn bản thường |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không có tệp | `None` |
| Không đọc được | `ValidationError` "Could not read file." |
| JSON list các object | List chuỗi đa ngôn ngữ |
| Còn lại | List các dòng (đã bỏ khoảng trắng, bỏ dòng rỗng) |
