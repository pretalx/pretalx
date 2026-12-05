# Bộ kiểm thử Hộp đen hợp nhất — V2-289 (`accept_team_invite`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_289_accept_team_invite.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `invite`, `user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `invite` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: tồn tại trong CSDL khi khóa select_for_update (first() trả về bản ghi invite hợp lệ) → chấp nhận lời mời và xóa invite; P2: không còn tồn tại trong CSDL (first() trả về None) → thoát sớm không tác động | không có (hàm không ném lỗi khi first() là None) | không có biên số – chỉ phân hoạch |
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng User hợp lệ → được thêm vào team.members và ghi log person=user | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-289-BB-01` | Phân hoạch | invite: P1; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=10).first() trả về locked_invite có team hợp lệ | accept_team_invite(invite=stub(pk=10), user=user) | Trả về None; team.members.add(user), team.save(), team.organiser.log_action('pretalx.invite.orga.accept', person=user, orga=True), locked_invite.delete() đều được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-289-BB-02` | Phân hoạch | invite: P2; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=99).first() trả về None | accept_team_invite(invite=stub(pk=99), user=user) | Trả về None; không gọi add, save, log_action, delete | Đúng như kết quả mong đợi | **Pass** |
