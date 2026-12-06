# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-327` (`CfPQuestionRemind.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/cfp.py`

Dưới đây là đặc tả Input / Output của unit `CfPQuestionRemind.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-327 `CfPQuestionRemind.form_valid`
`orga/views/cfp.py:594-618` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | Form | cung cấp `get_submissions()`, `get_speakers(submissions=...)` (0, 1 hoặc nhiều diễn giả), `cleaned_data["questions"]` (danh sách câu hỏi đã chọn hoặc rỗng/`None`), `get_question_queryset()` |
| `self.request.event` | thuộc tính `self` | Event | sự kiện hiện tại có `urls.user_submissions` để tạo `data["url"]` và lấy mẫu mail `MailTemplateRoles.QUESTION_REMINDER` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `form.cleaned_data["questions"]` rỗng / `None` | Fallback sang `form.get_question_queryset()` làm tập `questions` |
| `people` rỗng | Không gọi `missing_questions_for_speaker`, không tạo mail nháp, trả về `super().form_valid(form)` |
| Diễn giả có `missing` rỗng | Bỏ qua diễn giả đó, không gọi `render_template_to_mail` / `save_draft` |
| Diễn giả có `missing` khác rỗng | Tạo `data["questions"]` dạng danh sách markdown `- <question.question>` (`mark_safe`), gọi `render_template_to_mail` với `mail_template_by_role(event, QUESTION_REMINDER)`, `locale=person.effective_locale`, `context_kwargs={"user": Recipient(person)}`, gọi `save_draft(mail, to_speakers=[person])`, cuối cùng trả về `super().form_valid(form)` |
