# Bộ kiểm thử Hộp đen hợp nhất — V2-334 (`InvitationView.post`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_334_InvitationView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.user.is_anonymous`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.user.is_anonymous` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False (người dùng đã đăng nhập); P2: True (người dùng ẩn danh) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-334-BB-01` | Phân hoạch | user.is_anonymous: P1 (False) | request.user.is_anonymous = False, invitation.email = "a@example.com", stub accept_team_invite, promote_on_invitation_match, messages.info, reverse | view.post(request) | Gọi accept_team_invite(invitation, user=user), promote_on_invitation_match(user, "a@example.com"), messages.info(request, "You are now part of the team!") và trả về redirect 302 tới reverse("orga:event.list") | Đúng như kết quả mong đợi | **Pass** |
| `V2-334-BB-02` | Phân hoạch | user.is_anonymous: P2 (True) | request.user.is_anonymous = True, stub super().post | view.post(request, token="xyz") | Không gọi accept_team_invite, promote_on_invitation_match, messages.info; trả về kết quả super().post(request, token="xyz") | Đúng như kết quả mong đợi | **Pass** |
