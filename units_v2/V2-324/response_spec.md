# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-324` (`VerifyView.get_success_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/auth.py`

Dưới đây là đặc tả Input / Output của unit `VerifyView.get_success_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-324 `VerifyView.get_success_url`
`orga/views/auth.py:83-87` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | trùng người đang đăng nhập; khác |
| `verification_next` | phiên | str hoặc không có | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Trùng người đăng nhập, có `verification_next` | Giá trị đó (và xóa khỏi phiên) |
| Trùng người đăng nhập, không có | URL danh sách sự kiện |
| Khác người | URL đăng nhập, sau khi đăng nhập về danh sách sự kiện |
