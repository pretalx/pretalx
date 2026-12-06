# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-362` (`finalize_registration`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/domain/verification.py`

Dưới đây là đặc tả Input / Output của unit `finalize_registration` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-362 `finalize_registration`
`person/domain/verification.py:324-327` · hàm · V(G) 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `user` | tham số | `User` | đối tượng người dùng vừa đăng ký |
| `invited_email` | tham số từ khóa (mặc định `None`) | `str \| None` | email lời mời khớp (khiến `promote_on_invitation_match(user, invited_email)` trả về `True`) hoặc `None` / không khớp (`False`) |
| `event` | tham số từ khóa (mặc định `None`) | `Event \| None` | sự kiện truyền cho `send_verification_mail` |
| `orga` | tham số từ khóa (mặc định `False`) | `bool` | cờ ngữ cảnh orga truyền cho `send_verification_mail` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `promote_on_invitation_match(user, invited_email)` là truthy (`True`) | Trả về `None` ngay, không gọi `send_verification_mail` |
| `promote_on_invitation_match(user, invited_email)` là falsy (`False`) | Gọi `send_verification_mail(user, KIND_VERIFY, event=event, orga=orga)`, trả về `None` |
