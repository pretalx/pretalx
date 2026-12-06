# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-016` (`ProfileView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/cfp/views/user.py`

Dưới đây là đặc tả Input / Output của unit `ProfileView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-016 `ProfileView.post`
`cfp/views/user.py:140-199` · phương thức (view) · V(G) 9

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `POST["form"]` | request | str | `"cancel_email_change"`; tên form khác |
| form đăng nhập | request | form | không được gửi; gửi và hợp lệ; gửi và không hợp lệ. Khi hợp lệ: có / không yêu cầu đổi email; có / không đổi `contact_email` |
| form hồ sơ | request | form | tương tự; hợp lệ thì có / không có thay đổi |
| form câu hỏi | request | form | tương tự; hợp lệ thì có / không có thay đổi |

**Output** (xét theo thứ tự)

| Điều kiện | Kết quả |
|---|---|
| `form` = `"cancel_email_change"` | Hủy yêu cầu đổi email; thông báo đã hủy; chuyển về trang hồ sơ |
| Form đăng nhập được gửi và hợp lệ | Lưu. Nếu có yêu cầu đổi email: thông báo đã gửi thư xác nhận tới email mới. Nếu đổi `contact_email`: ghi nhật ký `pretalx.user.profile.update` |
| Form hồ sơ được gửi và hợp lệ | Lưu. Nếu có thay đổi: ghi nhật ký cập nhật hồ sơ |
| Form câu hỏi được gửi và hợp lệ | Lưu câu trả lời. Nếu có thay đổi: ghi nhật ký với câu trả lời cũ và mới |
| Ba trường hợp lưu ở trên | Thông báo "đã lưu" và chuyển về trang hồ sơ |
| Không form nào hợp lệ | Hiển thị lại trang hồ sơ kèm lỗi của form |

**Tùy chọn**
- Toàn bộ thao tác chạy trong một transaction.
