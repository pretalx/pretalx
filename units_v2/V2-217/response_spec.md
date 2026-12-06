# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-217` (`ActivityLogMixin.log`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/views/mixins.py`

Dưới đây là đặc tả Input / Output của unit `ActivityLogMixin.log` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-217 `ActivityLogMixin.log`
`api/views/mixins.py:130-142` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request.user` | tham số | `User` | người dùng ẩn danh (`is_anonymous=True`); người dùng đã đăng nhập nhưng không có quyền `self.log_permission` trên `self.event`; người dùng đã đăng nhập và có quyền `self.log_permission` trên `self.event` |
| `self.event`, `self.log_permission` | self | `Event`, `str` | sự kiện và tên quyền cần kiểm tra |
| `**kwargs` | tham số | `dict` | tham số định tuyến tùy chọn |

**Output**: `Response` (phân trang danh sách log) hoặc ném `rest_framework.exceptions.PermissionDenied`

| Điều kiện | Kết quả |
|---|---|
| `request.user.is_anonymous` là `True` hoặc `request.user.has_perm(self.log_permission, self.event)` là `False` | Ném `exceptions.PermissionDenied` |
| Người dùng đã đăng nhập và có quyền | Lấy `obj = self.get_object()`, truy vấn `obj.logged_actions().select_related("person", "event")`, phân trang qua `self.paginate_queryset(logs)`, serialize với `ActivityLogSerializer(page, many=True, context=self.get_serializer_context())` và trả về `self.get_paginated_response(serializer.data)` |
