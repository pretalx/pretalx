### U298 `set_verification_state`
`person/domain/verification.py:304-321` · hàm · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | trạng thái hiện tại bằng / khác `state` |
| `state` | tham số | `EmailVerificationState` | `VERIFIED`; `UNVERIFIED`; khác |
| `actor` | tham số | `User` | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `state` không phải `VERIFIED` / `UNVERIFIED` | `ValueError` |
| Trạng thái không đổi | `None`, không làm gì |
| Còn lại | Lưu trạng thái mới; ghi nhật ký `pretalx.user.email.verification.set` |
