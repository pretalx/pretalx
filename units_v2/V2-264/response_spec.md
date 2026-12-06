# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-264` (`QuestionColumnMixin.get_questions`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/table.py`

Dưới đây là đặc tả Input / Output của unit `QuestionColumnMixin.get_questions` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-264 `QuestionColumnMixin.get_questions`
`common/tables/table.py:35-38` · phương thức lớp (`@classmethod`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | Event \| None | `None` (falsy); đối tượng `event` hợp lệ |
| `user` | tham số | User \| None | `None`; user có `pk` falsy (`None` hoặc `0`); user có `pk` hợp lệ (truthy, VD: `pk >= 1`) |
| `cls.question_target` | thuộc tính lớp | str | giá trị `target` để lọc câu hỏi (VD: `"submission"`, `"speaker"`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `event` falsy, hoặc `user` falsy, hoặc `user.pk` falsy | Trả về `[]` (không gọi `questions_for_user`) |
| `event` truthy và `user` có `user.pk` truthy | Trả về `questions_for_user(event, user).filter(target=cls.question_target)` |
