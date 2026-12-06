# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-130` (`UserTokenAuthentication.authenticate_credentials`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/api/auth.py`

Dưới đây là đặc tả Input / Output của unit `UserTokenAuthentication.authenticate_credentials` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-130 `UserTokenAuthentication.authenticate_credentials`
`api/auth.py:26-46` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `key` | tham số | `str` | Chuỗi token khớp với bản ghi đang `active` trong `self.get_model()`, hoặc không tồn tại / hết hạn (gây `model.DoesNotExist`) |
| `token.user` | dữ liệu tra cứu từ `model` | `User` | Người dùng là organiser (`is_any_organiser(user, None) == True`) hoặc không phải organiser (`False`) |
| `token.last_used` | dữ liệu tra cứu từ `model` | `datetime \| None` | `None`; nhỏ hơn `now() - 1 phút`; lớn hơn hoặc bằng `now() - 1 phút` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Không tìm thấy token `active` theo `key` (`model.DoesNotExist`) | Ném `rest_framework.exceptions.AuthenticationFailed("Invalid token.")` |
| `is_any_organiser(token.user, None)` là `False` | Ném `rest_framework.exceptions.AuthenticationFailed("Invalid token.")` |
| Hợp lệ và `token.last_used` là `None` hoặc `< now() - 1 phút` | Cập nhật `token.last_used = now()`, gọi `token.save(update_fields=["last_used"])`, trả về `(token.user, token)` |
| Hợp lệ và `token.last_used >= now() - 1 phút` | Không cập nhật `last_used`, không gọi `token.save()`, trả về `(token.user, token)` |
