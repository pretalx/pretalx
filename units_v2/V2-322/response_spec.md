# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-322` (`AdminUserView.get_context_data`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/admin.py`

Dưới đây là đặc tả Input / Output của unit `AdminUserView.get_context_data` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-322 `AdminUserView.get_context_data`
`orga/views/admin.py:196-215` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.action` | thuộc tính `self` | str \| None | `"detail"`; giá trị khác (ví dụ `"list"`, `"update"`, `""`, `None`) |
| `self.object` | thuộc tính `self` | User | đối tượng người dùng đang xem chi tiết (chỉ dùng khi `self.action == "detail"`) |
| `self.history_tablist` | thuộc tính `self` | dict | bảng tab lịch sử để ghép vào `result["tablist"]` |
| `**kwargs` | tham số | dict | tham số truyền tiếp cho `super().get_context_data(**kwargs)` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.action == "detail"` | Trả về dict kế thừa từ `super().get_context_data(**kwargs)` bổ sung các khóa: `pending_email_expired`, `teams` (`prefetch_related("organiser", "limit_events", "organiser__events")`), `submissions` (`Submission.objects.with_scopes_disabled().filter(speakers__user=self.object).select_related("event")`), `tablist` (`{"teams": ..., "submissions": ..., **self.history_tablist}`), `history_with_objects=True`, `history_show_event=True` |
| `self.action != "detail"` | Trả về nguyên trạng dict từ `super().get_context_data(**kwargs)` mà không bổ sung các khóa trên |
