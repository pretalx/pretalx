# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-207` (`FeedbackView.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/agenda/views/talk.py`

Dưới đây là đặc tả Input / Output của unit `FeedbackView.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-207 `FeedbackView.form_valid`
`agenda/views/talk.py:296-302` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `form` | tham số | Form | đối tượng form hỗ trợ `.save()`, truyền vào `super().form_valid(form)` hoặc `super().form_invalid(form)` |
| `self.can_give_feedback` | thuộc tính `self` | bool | `True` (được phép gửi phản hồi) hoặc `False` (không được phép) |
| `self.request` | thuộc tính `self` | HttpRequest | request hiện tại dùng để gắn thông báo `messages.success` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.can_give_feedback` là `False` | Trả về `super().form_invalid(form)`, KHÔNG gọi `form.save()` và KHÔNG gửi `messages.success` |
| `self.can_give_feedback` là `True` | Gọi `result = super().form_valid(form)`, gọi `form.save()`, gọi `messages.success(self.request, phrases.agenda.feedback_success)`, trả về `result` |
