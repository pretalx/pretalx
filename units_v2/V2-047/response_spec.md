# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-047` (`EventAuth.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/auth.py`

Dưới đây là đặc tả Input / Output của unit `EventAuth.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-047 `EventAuth.post`
`cfp/views/auth.py:145-181` · phương thức (`@staticmethod`) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.POST["session"]` | `request` | `str \| None` | khóa session hợp lệ trỏ tới `parent` session có chứa `child_session_<event.pk>`; session hỏng/gây `SuspiciousOperation` hoặc `KeyError`; `parent` session hỏng hoặc thiếu `child_session_<event.pk>` |
| `request.POST["target"]` | `request` | `str \| None` | không có / rỗng; `"cfp"`; `"schedule"`; `"wip_schedule"`; giá trị chuỗi khác |
| `request.event` | `request` | `Event` | sự kiện có `pk`, `urls.base`, `urls.schedule`, `cfp.urls.public`, `wip_schedule.urls.public` |
| `request.session` | `request` | `dict` | session hiện tại để ghi `pretalx_event_access_<event.pk>` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `store.load()` hoặc `sparent.load()` ném `SuspiciousOperation` / `KeyError` | Ném `PermissionDenied` |
| `f"child_session_{request.event.pk}"` không có trong `parentdata` | Ném `PermissionDenied` |
| Hợp lệ, không có `target` hoặc `target` không khớp 3 case | Ghi `request.session[key] = parent`, trả về `redirect(request.event.urls.base)` |
| Hợp lệ, `target == "cfp"` | Ghi `request.session[key] = parent`, trả về `redirect(request.event.cfp.urls.public)` |
| Hợp lệ, `target == "schedule"` | Ghi `request.session[key] = parent`, trả về `redirect(request.event.urls.schedule)` |
| Hợp lệ, `target == "wip_schedule"` | Ghi `request.session[key] = parent`, trả về `redirect(request.event.wip_schedule.urls.public)` |
