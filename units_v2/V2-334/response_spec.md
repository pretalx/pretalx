# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-334` (`InvitationView.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/event.py`

Dưới đây là đặc tả Input / Output của unit `InvitationView.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-334 `InvitationView.post`
`orga/views/event.py:554-560` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.user` | thuộc tính `self.request` | `User` | người dùng đã đăng nhập (`is_anonymous == False`); người dùng ẩn danh (`is_anonymous == True`) |
| `self.invitation` | thuộc tính `self` | `TeamInvite` | lời mời có thuộc tính `.email` |
| `*args`, `**kwargs` | tham số | tuple, dict | tham số truyền tiếp cho `super().post` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `not self.request.user.is_anonymous` | Gọi `accept_team_invite(self.invitation, user=self.request.user)`, `promote_on_invitation_match(self.request.user, self.invitation.email)`, `messages.info(self.request, "You are now part of the team!")` và trả về `redirect(reverse("orga:event.list"))` |
| `self.request.user.is_anonymous` | Không gọi các hàm chấp nhận lời mời, trả về kết quả của `super().post(*args, **kwargs)` |
