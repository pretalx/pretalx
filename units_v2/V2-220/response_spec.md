# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-220` (`ScheduleViewSet.redirect_version`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/schedule.py`

Dưới đây là đặc tả Input / Output của unit `ScheduleViewSet.redirect_version` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-220 `ScheduleViewSet.redirect_version`
`api/views/schedule.py:143-156` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.query_params` | tham số `request` | Mapping | có `latest` (truthy) → truy vấn `"latest"`; không có `latest` và có `version` (str) → truy vấn theo `version`; không có cả hai (`version=None`) |
| `event` | tham số | str | slug sự kiện hợp lệ |
| `self.event` & kết quả `get_schedule(self.event, version)` | trạng thái `self` / truy vấn | `Schedule \| None` | tìm thấy đối tượng `schedule` có `pk`; hoặc `None` |
| `self.has_perm("view", schedule)` | trạng thái `self` | bool | `True` (có quyền xem) hoặc `False` (không có quyền xem) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `schedule` tồn tại và `self.has_perm("view", schedule)` là `True` | `HttpResponse` (200, `content_type="text/plain"`) chứa URL tuyệt đối của `api:schedule-detail` ứng với `event` và `schedule.pk` |
| `schedule` là `None` hoặc `self.has_perm("view", schedule)` là `False` | Ném `Http404` |
