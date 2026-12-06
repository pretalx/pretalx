# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-087` (`ComposeMailBaseView.get_form_kwargs`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/mails.py`

Dưới đây là đặc tả Input / Output của unit `ComposeMailBaseView.get_form_kwargs` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-087 `ComposeMailBaseView.get_form_kwargs`
`orga/views/mails.py:461-481` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `super().get_form_kwargs()` | lớp cha | dict | có hoặc không có khóa `"initial"` |
| `self.request.event` | thuộc tính `self.request` | Event | đối tượng sự kiện hiện tại |
| `self.request.GET` | thuộc tính `self.request` | Mapping[str, str] | có/không có khóa `"template"` (PK mẫu email); có/không có các khóa trùng với `self.form_class.base_fields` |
| `MailTemplate.objects.filter(pk=...).first()` | CSDL / ORM | MailTemplate \| None | tìm thấy `template` (có `subject`, `text`, `reply_to`, `bcc`) hoặc `None` |
| `self.form_class.base_fields` | thuộc tính `self.form_class` | dict[str, Field] | rỗng `{}` hoặc chứa tên các trường của form |
| `get_send_mail_exceptions(self.request)` | hàm kiểm tra điều kiện gửi | list[str] | rỗng `[]` (`may_skip_queue=True`) hoặc không rỗng (`may_skip_queue=False`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Mọi trường hợp | Trả về `kwargs` chứa `kwargs["event"] = self.request.event`, `kwargs["initial"]`, và `kwargs["may_skip_queue"] = not bool(errors)` |
| `"template" in self.request.GET` và tìm thấy `MailTemplate` | Gán `initial["subject"]`, `initial["text"]`, `initial["reply_to"]`, `initial["bcc"]` từ `template` |
| `"template" in self.request.GET` và không tìm thấy `MailTemplate` (`None`) | Giữ nguyên `initial` (không thêm các trường mẫu) |
| Có `key` thuộc `self.form_class.base_fields` nằm trong `self.request.GET` | Gán (hoặc ghi đè) `initial[key] = self.request.GET.get(key)` |
| `get_send_mail_exceptions(self.request)` rỗng / không rỗng | `kwargs["may_skip_queue"]` tương ứng là `True` / `False` |
