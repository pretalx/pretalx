# Bộ kiểm thử Hộp đen hợp nhất — V2-233 (`SubmissionInviteAcceptView.post`)

- **File nguồn:** `src/pretalx/cfp/views/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_233_SubmissionInviteAcceptView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.can_accept_invite`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.can_accept_invite` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False → báo lỗi và redirect về self.request.event.urls.user; P2: True → chấp nhận lời mời và redirect về cfp:event.user.view | không có | không có biên số – kiểu bool chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-233-BB-01` | Phân hoạch | self.can_accept_invite: P1 | can_accept_invite = False; event.urls.user = '/ev/me/' | view.post(request) | Gọi messages.error, không gọi accept_invitation/promote_on_invitation_match, redirect về '/ev/me/' | Đúng như kết quả mong đợi | **Pass** |
| `V2-233-BB-02` | Phân hoạch | self.can_accept_invite: P2 | can_accept_invite = True; invitation.email = 's@example.com'; event.slug = 'ev' | view.post(request) | Gọi accept_invitation, promote_on_invitation_match, messages.success, redirect về ('cfp:event.user.view', event='ev') | Đúng như kết quả mong đợi | **Pass** |
