# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-305` (`WriteSessionMailForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/mail/interfaces/forms/compose.py`

Dưới đây là đặc tả Input / Output của unit `WriteSessionMailForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-305 `WriteSessionMailForm.__init__`
`mail/interfaces/forms/compose.py:116-139` · hàm khởi tạo (`__init__`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số keyword | `Event` | có `event.locales` (danh sách mã ngôn ngữ: 0, 1, hoặc ≥ 2 phần tử) và `event.submissions` (có `.none()`, `.order_by("title")`) |
| `filtered_submissions` | tham số keyword | `QuerySet \| None` | `None` (mặc định → dùng `event.submissions.none()`); đối tượng queryset/danh sách đã lọc |
| `has_filters` | tham số keyword | `bool` | `False` (mặc định); `True` |
| `*args, **kwargs` | tham số | `tuple, dict` | truyền tiếp cho `super().__init__(*args, event=event, **kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `filtered_submissions is None` | `self.filtered_submissions` được gán bằng `event.submissions.none()` |
| `filtered_submissions is not None` | `self.filtered_submissions` giữ nguyên giá trị truyền vào |
| Mọi trường hợp hợp lệ | Gán `self.event = event`, `self.has_filters = has_filters`, `self.warnings = []`; `self.fields["submissions"].choices` gồm `[(sub.code, sub.title), ...]` theo `order_by("title")`; `self.fields["speakers"].queryset` lấy từ `filter_reachable(submitters_for_event(event, include_bare=True)).order_by(Lower("effective_name"))` và `label_from_instance` gọi `obj.get_display_name()` |
| `len(event.locales) > 1` | Gán `self.fields["subject"].help_text` là chuỗi hướng dẫn đa ngôn ngữ |
| `len(event.locales) <= 1` | Không ghi đè `self.fields["subject"].help_text` |
