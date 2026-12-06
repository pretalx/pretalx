# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-192` (`question_answer_summary`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/submission/domain/queries/question.py`

Dưới đây là đặc tả Input / Output của unit `question_answer_summary` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-192 `question_answer_summary`
`submission/domain/queries/question.py:211-241` · hàm · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `question` | tham số từ khóa | `Question` | có `question.variant` thuộc `QuestionVariant` (`CHOICES`, `MULTIPLE`, `FILE`, hoặc các loại khác như `TEXT`/`STRING`/`NUMBER`/`BOOLEAN`) và `question.answers` (manager/queryset hỗ trợ `.filter(...).order_by("pk").distinct()`) |
| `talks` | tham số từ khóa | `QuerySet \| Iterable` | tập bài nộp để lọc câu trả lời và truyền cho `count_missing_answers` |
| `speakers` | tham số từ khóa | `QuerySet \| Iterable` | tập diễn giả để lọc câu trả lời và truyền cho `count_missing_answers` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `question.variant` là `CHOICES` hoặc `MULTIPLE` | `dict` gồm `"answer_count"` (`answers.count()`), `"missing_answers"` (`count_missing_answers(...)`), `"grouped_answers"` = `answers.order_by("options").values("options", "options__answer").annotate(count=Count("id")).order_by("-count")` |
| `question.variant` là `FILE` | `dict` với `"grouped_answers"` = `[{"answer": answer, "count": 1} for answer in answers]` |
| `question.variant` thuộc các biến thể khác (`case _`) | `dict` với `"grouped_answers"` = `answers.order_by("answer").values("answer").annotate(count=Count("id")).order_by("-count")` |
