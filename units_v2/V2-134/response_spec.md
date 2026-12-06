# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-134` (`TeamSerializer.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/serializers/team.py`

Dưới đây là đặc tả Input / Output của unit `TeamSerializer.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-134 `TeamSerializer.__init__`
`api/serializers/team.py:78-99` · hàm khởi tạo (`__init__`) · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs["context"]["request"]` | tham số `kwargs` | `Request \| None` | Vắng `context` / vắng `request` / `request` không có `organiser`; hoặc `request` có thuộc tính `organiser` (có `events.all()`) |
| `self.instance` | trạng thái `self` (thiết lập qua `super().__init__`) | `Team \| list \| None` | `None`; `list` (chế độ `many=True`); đối tượng `Team` chưa lưu (`_state.adding == True`); đối tượng `Team` đã lưu (`_state.adding == False`, có `events.all()`, `members.all()`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `request` tồn tại và có thuộc tính `organiser` | Cập nhật `queryset` cho `limit_events` (`request.organiser.events.all()`), `limit_tracks` (`Track.objects.filter(event__organiser=request.organiser)`), `invites` (`TeamInvite.objects.filter(team__organiser=request.organiser)`) |
| Không có `request` hoặc `request` không có `organiser` | Giữ nguyên `queryset` mặc định của các trường trên |
| `self.instance` khác `None`, không phải `list`, và `not self.instance._state.adding` | Cập nhật `queryset` cho `limit_events` (`self.instance.events.all()`, ghi đè nếu đã gán trước đó) và `members` (`self.instance.members.all()`) |
| `self.instance` là `None`, là `list`, hoặc `_state.adding` là `True` | Không cập nhật `limit_events` / `members` theo `self.instance` |
