# Bộ kiểm thử Hộp đen hợp nhất — V2-168 (`create_team_invite`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_168_create_team_invite.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `email so với team.members & team.invites`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `email so với team.members & team.invites` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: chưa là thành viên và chưa được mời → tạo TeamInvite, gọi send_team_invite(invite) và trả về invite | P2: đã tồn tại trong team.members (so khớp email__iexact) → ValidationError; P3: chưa là thành viên nhưng đã tồn tại trong team.invites (so khớp email__iexact) → ValidationError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-168-BB-01` | Phân hoạch | email: P2 | team.members có alice@example.com | create_team_invite(team=team, email='ALICE@example.com') | Ném ValidationError('This user is already a member of the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-02` | Phân hoạch | email: P3 | team.members không có bob@example.com; team.invites đã có bob@example.com | create_team_invite(team=team, email='Bob@example.com') | Ném ValidationError('This user has already been invited to the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-03` | Phân hoạch | email: P1 | team.members và team.invites đều không có new@example.com | create_team_invite(team=team, email='new@example.com') | Tạo invite qua TeamInvite.objects.create(team=team, email='new@example.com'), gọi send_team_invite(invite) và trả về invite | Đúng như kết quả mong đợi | **Pass** |
