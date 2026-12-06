# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-086` (`MailDetail.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/mails.py`

Dưới đây là đặc tả Input / Output của unit `MailDetail.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-086 `MailDetail.get_context_data`
`orga/views/mails.py:350-378` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.history_log_entries` | thuộc tính `self` | Any (sequence \| None) | truthy (có nhật ký lịch sử) hoặc falsy (rỗng/`None`) |
| `self.history_tablist` | thuộc tính `self` | dict | từ điển tab lịch sử dùng khi `history_log_entries` truthy |
| `self.permission_action` | thuộc tính `self` | str | `"edit"` (có quyền sửa) hoặc giá trị khác (vd `"view"`) |
| `self.object.has_error` | thuộc tính `self.object` | bool | `True` (nhãn `"Save and retry"`) hoặc `False` (nhãn `"Save and send"`) |
| `self.object.state` | thuộc tính `self.object` | `QueuedMailStates` | `QueuedMailStates.DRAFT` hoặc trạng thái khác (`SENT`, `FAILED`, ...) |
| `self.object.template_id` | thuộc tính `self.object` | int \| None | truthy (có ID mẫu email) hoặc `None` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.history_log_entries` truthy | Bổ sung `context["tablist"] = {"email": _("Email"), **self.history_tablist}` |
| `self.history_log_entries` falsy | Không đặt khóa `"tablist"` |
| `self.permission_action == "edit"` | Đặt `context["submit_buttons"]` (nút gửi có nhãn `"Save and retry"` nếu `has_error=True`, ngược lại `"Save and send"`) và `context["submit_buttons_extra"]` (2 liên kết xóa: `urls.delete` và `f"{urls.delete}?all"`) |
| `self.permission_action != "edit"` và `self.object.state != DRAFT` và `self.object.template_id` truthy | Đặt `copy_to_draft_url = f"{compose_mails_sessions}?template={pk}"` và `copy_to_draft_method = "get"` |
| `self.permission_action != "edit"` và `self.object.state != DRAFT` và `self.object.template_id` falsy | Đặt `copy_to_draft_url = self.object.urls.copy` và `copy_to_draft_method = "post"` |
| `self.permission_action != "edit"` và `self.object.state == DRAFT` | Không đặt `submit_buttons` và không đặt `copy_to_draft_url` |
