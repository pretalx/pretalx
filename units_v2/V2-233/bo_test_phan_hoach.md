# V2-233 · `SubmissionInviteAcceptView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 735–742)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_233_SubmissionInviteAcceptView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.can_accept_invite``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.can_accept_invite` | P1: `False` → báo lỗi và redirect về `self.request.event.urls.user`; P2: `True` → chấp nhận lời mời, promote xác thực, báo thành công và redirect về `cfp:event.user.view` | không có | không có biên số – kiểu bool, chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-233-BB-01 | `self.can_accept_invite`: P1 | `can_accept_invite = False`, `event.urls.user = "/ev/me/"` | `view.post(request)` | Gọi `messages.error`, không gọi `accept_invitation`/`promote_on_invitation_match`, redirect về `"/ev/me/"` | Đúng như kết quả mong đợi | Pass |
| V2-233-BB-02 | `self.can_accept_invite`: P2 | `can_accept_invite = True`, `invitation.email = "s@example.com"`, `event.slug = "ev"` | `view.post(request)` | Gọi `accept_invitation`, `promote_on_invitation_match`, `messages.success`, redirect về `("cfp:event.user.view", event="ev")` | Đúng như kết quả mong đợi | Pass |
