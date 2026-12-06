# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-158` (`QuestionColumn.render`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/tables/columns.py`

Dưới đây là đặc tả Input / Output của unit `QuestionColumn.render` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-158 `QuestionColumn.render`
`common/tables/columns.py:514-525` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `record` | tham số | `Any` | bản ghi bảng, truyền vào `table.get_answer_for_question(record, self.question.id)` và `super().render(...)` |
| `table` | tham số | đối tượng bảng | có `get_answer_for_question(record, question_id)` trả về câu trả lời truthy hoặc falsy (`None`); thuộc tính `table.context` có thể không tồn tại, bằng `None`, hoặc là đối tượng `Context`/dict hợp lệ |
| `value`, `bound_column`, `**kwargs` | tham số | `Any` | chuyển tiếp cho `super().render(...)` |
| `self.question`, `self.placeholder` | thuộc tính `self` | `Question`, `str` | `self.question.id` để tra cứu câu trả lời; `self.placeholder` trả về khi không có câu trả lời |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `table.get_answer_for_question(record, self.question.id)` falsy (`None` / rỗng) | Trả về `self.placeholder`, không gọi `super().render` |
| Có câu trả lời truthy và `table` chưa có thuộc tính `context` hoặc `table.context is None` | Khởi tạo `table.context = Context()`, gán `table.context["answer"] = answer`, trả về `super().render(record, table, value, bound_column, **kwargs)` |
| Có câu trả lời truthy và `table.context` đã tồn tại khác `None` | Giữ nguyên đối tượng `table.context`, gán `table.context["answer"] = answer`, trả về `super().render(record, table, value, bound_column, **kwargs)` |
