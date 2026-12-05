# Kiểm thử Hộp đen hợp nhất — V2-168 (`create_team_invite`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_168_create_team_invite.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email so với team.members & team.invites | P1: chưa là thành viên và chưa được mời → tạo TeamInvite, gọi send_team_invite(invite) và trả về invite | P2: đã tồn tại trong team.members (so khớp email__iexact) → ValidationError; P3: chưa là thành viên nhưng đã tồn tại trong team.invites (so khớp email__iexact) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-168-BB-01` | Phân hoạch | email: P2 | team.members có alice@example.com | create_team_invite(team=team, email='ALICE@example.com') | Ném ValidationError('This user is already a member of the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-02` | Phân hoạch | email: P3 | team.members không có bob@example.com; team.invites đã có bob@example.com | create_team_invite(team=team, email='Bob@example.com') | Ném ValidationError('This user has already been invited to the team.'), không gọi TeamInvite.objects.create và send_team_invite | Đúng như kết quả mong đợi | **Pass** |
| `V2-168-BB-03` | Phân hoạch | email: P1 | team.members và team.invites đều không có new@example.com | create_team_invite(team=team, email='new@example.com') | Tạo invite qua TeamInvite.objects.create(team=team, email='new@example.com'), gọi send_team_invite(invite) và trả về invite | Đúng như kết quả mong đợi | **Pass** |
