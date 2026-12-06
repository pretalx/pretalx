# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-179` (`MailDelete.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/mails.py`

Dưới đây là đặc tả Input / Output của unit `MailDelete.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-179 `MailDelete.post`
`orga/views/mails.py:250-276` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `request` | tham số | HttpRequest | yêu cầu HTTP POST |
| `self.queryset` | thuộc tính `self` | sequence/QuerySet các đối tượng Mail | rỗng `[]`; gồm 1 mail; gồm ≥ 2 mail |
| `self.action_back_url` | thuộc tính `self` | `str` | đường dẫn chuyển hướng sau khi xử lý |
| `self.request.user` | thuộc tính `self` | đối tượng User | người thực hiện hành động xóa để ghi log `pretalx.mail.delete` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.queryset` rỗng (`len == 0`) | Gọi `messages.error(request, "This email either does not exist or cannot be discarded because it was sent already.")`, không xóa mail nào, trả về `redirect(self.action_back_url)` |
| `len(self.queryset) == 1` | Gọi `mail.log_action("pretalx.mail.delete", person=self.request.user, orga=True)` và `mail.delete()`, gọi `messages.success(request, "The email has been discarded.")`, trả về `redirect(self.action_back_url)` |
| `len(self.queryset) >= 2` | Ghi log và xóa từng mail, gọi `messages.success(request, "{count} emails have been discarded.")`, trả về `redirect(self.action_back_url)` |
