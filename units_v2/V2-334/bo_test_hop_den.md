# Kiểm thử Hộp đen hợp nhất — V2-334 (`InvitationView.post`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_334_InvitationView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.user.is_anonymous | P1: False (người dùng đã đăng nhập); P2: True (người dùng ẩn danh) | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-334-BB-01` | Phân hoạch | user.is_anonymous: P1 (False) | request.user.is_anonymous = False, invitation.email = "a@example.com", stub accept_team_invite, promote_on_invitation_match, messages.info, reverse | view.post(request) | Gọi accept_team_invite(invitation, user=user), promote_on_invitation_match(user, "a@example.com"), messages.info(request, "You are now part of the team!") và trả về redirect 302 tới reverse("orga:event.list") | Đúng như kết quả mong đợi | **Pass** |
| `V2-334-BB-02` | Phân hoạch | user.is_anonymous: P2 (True) | request.user.is_anonymous = True, stub super().post | view.post(request, token="xyz") | Không gọi accept_team_invite, promote_on_invitation_match, messages.info; trả về kết quả super().post(request, token="xyz") | Đúng như kết quả mong đợi | **Pass** |
