# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-326` (`RecoverView.form_valid`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/auth.py`

Dưới đây là đặc tả Input / Output của unit `RecoverView.form_valid` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-326 `RecoverView.form_valid`
`orga/views/auth.py:138-144` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.kwargs.get("token")` | thuộc tính `self` | str \| None | token đặt lại mật khẩu hợp lệ; token không hợp lệ / hết hạn / `None` |
| `form.cleaned_data["password"]` | thuộc tính tham số `form` | str | mật khẩu mới sau khi form đã kiểm lệ |
| `self.request` | thuộc tính `self` | HttpRequest | request dùng để gắn thông báo `messages.success` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `change_password_after_reset(token, password)` trả về falsy (`False`) | Gọi và trả về `self.token_invalid()`; không gọi `messages.success` và không gọi `super().form_valid(form)` |
| `change_password_after_reset(token, password)` trả về truthy (`True`) | Gọi `messages.success(self.request, phrases.cfp.auth_reset_success)` và trả về `super().form_valid(form)` |
