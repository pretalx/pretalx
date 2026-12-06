### V2-307 `MailTemplate.clean`
`mail/models/templates.py:102-116` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.text` | thuộc tính `self` | `str \| LazyI18nString \| None` | rỗng (`None`, `""`); không rỗng (hợp lệ hoặc chứa liên kết markdown có `href` rỗng) |
| `self.event_id` | thuộc tính `self` | `int \| None` | `None` / `0` (chưa gắn event); số nguyên dương hợp lệ |
| `self.event` | thuộc tính `self` | `Event` | đối tượng event tương ứng với `self.event_id` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not self.text` hoặc `not self.event_id` | Gọi `super().clean()`, bỏ qua `validate_text_no_empty_links`, trả về `None` |
| `self.text` và `self.event_id` đều truthy, `validate_text_no_empty_links` hợp lệ | Gọi `super().clean()` và `validate_text_no_empty_links(self.text, placeholders_for_template(self), self.event)`, không ném lỗi (trả về `None`) |
| `self.text` và `self.event_id` đều truthy, `validate_text_no_empty_links` ném `ValidationError` | Bắt `exc` và ném lại `ValidationError({"text": exc.messages})` |
