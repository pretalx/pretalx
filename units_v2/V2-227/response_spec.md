# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-227` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/auth.py`

Dưới đây là đặc tả Input / Output của unit `VerifyView.get_success_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-227 `VerifyView.get_success_url`
`cfp/views/auth.py:45-51` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | bằng `self.request.user` hoặc khác `self.request.user` |
| `self.request.event` | trạng thái `self.request` | `Event` | có thuộc tính `slug` hợp lệ |
| `self.request.session` | trạng thái `self.request` | `dict` / Session | có khóa `"verification_next"` (chuỗi URL truthy) hoặc không có / rỗng |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.request.user == user` và `self.request.session` có `"verification_next"` truthy | Lấy (pop) và trả về giá trị `"verification_next"` |
| `self.request.user == user` và không có `"verification_next"` (hoặc falsy) | Trả về `reverse("cfp:event.user.submissions", kwargs={"event": self.request.event.slug})` |
| `self.request.user != user` | Trả về `build_login_redirect_url(self.request.event, target)` (không pop `"verification_next"`) |
