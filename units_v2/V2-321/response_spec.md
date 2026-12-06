# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-321` (`TestMailView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/admin.py`

Dưới đây là đặc tả Input / Output của unit `TestMailView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-321 `TestMailView.post`
`orga/views/admin.py:69-106` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `ADMINS` | cấu hình | list email | rỗng; có |
| gửi thư | môi trường | — | thành công; `OSError` / `SMTPException` |

**Output**: chuyển hướng tới bảng điều khiển quản trị, kèm thông báo

| Điều kiện | Kết quả |
|---|---|
| Không có email quản trị | Lỗi "No administrator email addresses are configured. …"; không gửi |
| Gửi được | Thư thử "pretalx test email" tới mọi email quản trị; thông báo "Test email sent successfully to: <ds email>" |
| Gửi lỗi | Thông báo "Failed to send test email: <lỗi>" |
