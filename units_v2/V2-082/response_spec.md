# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-082` (`MailTemplateForm.grouped_placeholders`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/forms/template.py`

Dưới đây là đặc tả Input / Output của unit `MailTemplateForm.grouped_placeholders` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-082 `MailTemplateForm.grouped_placeholders`
`mail/interfaces/forms/template.py:35-49` · thuộc tính (`@cached_property`) · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.get_valid_placeholders(ignore_data=True)` | phương thức `self` | dict[str, Placeholder] | rỗng `{}`; hoặc chứa các placeholder với `is_visible` (`True`/`False`), `required_context` (tập/danh sách chuỗi), `render_sample(self.event)` (chuỗi văn bản/HTML) |
| `self.event` | thuộc tính `self` | Event \| Any | đối tượng sự kiện truyền vào `placeholder.render_sample(self.event)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `placeholders` rỗng `{}` | Trả về `defaultdict(list)` rỗng |
| `placeholder.is_visible` là `False` | Bỏ qua placeholder đó (không gọi `render_sample`, không đưa vào kết quả) |
| `placeholder.is_visible` là `True` và `required_context` chứa ít nhất 1 khóa trong `["slot", "submission", "user", "event", "other"]` | Gán `placeholder.rendered_sample = escape(placeholder.render_sample(self.event))` và đưa vào nhóm có độ ưu tiên cao nhất đầu tiên trong danh sách `specificity` |
| `placeholder.is_visible` là `True` và `required_context` không chứa khóa nào trong `specificity` | Gán `placeholder.rendered_sample` đã escape và đưa vào nhóm `"other"` |
