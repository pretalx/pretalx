### V2-233 `SubmissionInviteAcceptView.post`
`cfp/views/user.py:735-742` · phương thức (`@transaction.atomic`) · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.can_accept_invite` | thuộc tính `self` | bool | `False` (không đủ điều kiện chấp nhận lời mời); `True` (đủ điều kiện chấp nhận) |
| `self.request` | thuộc tính `self` | HttpRequest | chứa `user`, `event.slug`, `event.urls.user` |
| `self.invitation` | thuộc tính `self` | object | đối tượng lời mời có thuộc tính `email` |
| `request, *args, **kwargs` | tham số | HttpRequest / tuple / dict | đối số HTTP POST chuẩn của Django View |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `self.can_accept_invite` là `False` | Gọi `messages.error(self.request, _("You cannot accept this invitation."))`, không gọi `accept_invitation` / `promote_on_invitation_match`, trả về `redirect(self.request.event.urls.user)` |
| `self.can_accept_invite` là `True` | Gọi `accept_invitation(self.invitation, user=self.request.user)`, `promote_on_invitation_match(self.request.user, self.invitation.email)`, `messages.success(self.request, phrases.cfp.invite_accepted)`, trả về `redirect("cfp:event.user.view", event=self.request.event.slug)` |
