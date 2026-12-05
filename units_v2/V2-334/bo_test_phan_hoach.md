# V2-334 · `InvitationView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 554–560)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_334_InvitationView_post.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.user.is_anonymous` | P1: `False` (người dùng đã đăng nhập); P2: `True` (người dùng ẩn danh) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-334-BB-01 | `user.is_anonymous`: P1 (`False`) | `request.user.is_anonymous = False`, `invitation.email = "a@example.com"`, stub `accept_team_invite`, `promote_on_invitation_match`, `messages.info`, `reverse` | `view.post(request)` | Gọi `accept_team_invite(invitation, user=user)`, `promote_on_invitation_match(user, "a@example.com")`, `messages.info(request, "You are now part of the team!")` và trả về redirect 302 tới `reverse("orga:event.list")` | Đúng như kết quả mong đợi | Pass |
| V2-334-BB-02 | `user.is_anonymous`: P2 (`True`) | `request.user.is_anonymous = True`, stub `super().post` | `view.post(request, token="xyz")` | Không gọi `accept_team_invite`, `promote_on_invitation_match`, `messages.info`; trả về kết quả `super().post(request, token="xyz")` | Đúng như kết quả mong đợi | Pass |
