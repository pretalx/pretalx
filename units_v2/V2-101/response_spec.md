# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-101` (`AnswerSerializer.validate`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/question.py`

Dưới đây là đặc tả Input / Output của unit `AnswerSerializer.validate` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-101 `AnswerSerializer.validate`
`api/serializers/question.py:274-297` · phương thức (validator) · V(G) 4

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dict | có / không có `options`; có / không có `answer_file` |
| câu hỏi | `data["question"]` hoặc câu hỏi của instance | `Question` | kiểu nhiều lựa chọn; kiểu file; kiểu khác |
| `question.min_options`, `max_options` | DB | int hoặc `None` | số lựa chọn dưới min; trong khoảng; trên max |
| `question.allowed_file_types` | DB | danh sách loại file | — |
| phần mở rộng của `answer_file` | tham số | str | thuộc danh sách cho phép (so sánh chữ thường); không thuộc |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Câu hỏi nhiều lựa chọn, có `options`, số lựa chọn ngoài [min, max] | `ValidationError` gắn ở trường `options` |
| Câu hỏi kiểu file, có `answer_file`, phần mở rộng không được phép | `ValidationError` ở `answer_file`: "This file type is not allowed for this question, it has to be one of: …" |
| Còn lại | Trả về `data` |
