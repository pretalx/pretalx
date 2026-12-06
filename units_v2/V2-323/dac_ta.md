### V2-323 `AdminUserVerificationView.post`
`orga/views/admin.py:234-245` · phương thức · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `kwargs["code"]` | tham số | str | mã user tồn tại trong hệ thống; mã user không tồn tại |
| `request.POST["state"]` | thuộc tính tham số `request` | str \| None | `EmailVerificationState.VERIFIED`; `EmailVerificationState.UNVERIFIED`; giá trị khác hoặc thiếu (`None`) |
| `request.user` | thuộc tính tham số `request` | User | quản trị viên thực hiện thao tác (`actor`) |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `kwargs["code"]` không tồn tại | Phát sinh `Http404` |
| `state` thuộc `(EmailVerificationState.VERIFIED, EmailVerificationState.UNVERIFIED)` | Gọi `set_verification_state(user, state, actor=request.user)`, gửi `messages.success(request, phrases.base.saved)`, và trả về `redirect(reverse("orga:admin.user.detail", kwargs={"code": user.code}))` |
| `state` không thuộc 2 giá trị trên | Không gọi `set_verification_state`, gửi `messages.error(request, phrases.base.error_saving_changes)`, và trả về `redirect(reverse("orga:admin.user.detail", kwargs={"code": user.code}))` |
