# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-272` (`CRUDView.permission_denied`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/views/generic.py`

Dưới đây là đặc tả Input / Output của unit `CRUDView.permission_denied` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-272 `CRUDView.permission_denied`
`common/views/generic.py:340-347` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.event` | thuộc tính `self.request` | Event \| None | đối tượng event (truthy); `None` hoặc không có thuộc tính `event` |
| `self.request.user.is_anonymous` | thuộc tính `self.request.user` | bool | `True` (chưa đăng nhập); `False` (đã đăng nhập) |
| `self.request.resolver_match.namespaces` | thuộc tính `self.request.resolver_match` | list[str] | chứa `"cfp"`; không chứa `"cfp"` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `getattr(self.request, "event", None)` truthy VÀ `self.request.user.is_anonymous` là `True` VÀ `"cfp"` thuộc `self.request.resolver_match.namespaces` | Trả về `get_login_redirect(self.request)` |
| Bất kỳ điều kiện nào ở trên sai | Ném `Http404` |
