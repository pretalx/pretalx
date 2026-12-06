# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-015` (`AnswerCreateSerializer.validate`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/question.py`

Dưới đây là đặc tả Input / Output của unit `AnswerCreateSerializer.validate` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-015 `AnswerCreateSerializer.validate`
`api/serializers/question.py:355-388` · phương thức · V(G) 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `data` | tham số | dict | chứa `question`, tùy chọn `options`, và trường mục tiêu (`submission` / `speaker` / `review`) |
| `question` (từ `get_with_fallback(data, "question")`) | `data` / `self` | đối tượng Question | `variant` ∈ `{CHOICES, MULTIPLE}` hoặc biến thể khác (vd. `STRING`, `NUMBER`); `target` ∈ `{SUBMISSION, SPEAKER, REVIEWER}`; `pk` |
| `options` (từ `get_with_fallback(data, "options")`) | `data` / `self` | list[AnswerOption] / rỗng / None | rỗng hoặc danh sách option có `option.question_id == question.pk` hoặc khác `question.pk` |
| các trường target (`submission`, `speaker`, `review`) | `data` / `self` | object / None | trường tương ứng `question.target` có giá trị hoặc thiếu; các trường thuộc target khác đều rỗng hoặc có giá trị |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `question.variant` ∈ `{CHOICES, MULTIPLE}` và `options` rỗng / `None` | Raise `ValidationError({"options": "This field is required for choice or multiple-choice question."})` |
| `question.variant` ∈ `{CHOICES, MULTIPLE}` và có `option.question_id != question.pk` | Raise `ValidationError({"options": f"Option {option.pk} does not belong to question {question.pk}."})` |
| Thiếu trường target bắt buộc theo `question.target` | Raise `ValidationError({required_input: f"This field is required for {target} questions."})` |
| Có thiết lập trường thuộc target khác `question.target` | Raise `ValidationError({other_input: f"Cannot set {other_input} for {target} question."})` |
| Mọi điều kiện hợp lệ | Trả về kết quả của `super().validate(data)` |
