# Kiểm thử Hộp đen hợp nhất — V2-289 (`accept_team_invite`)

- **File nguồn:** `src/pretalx/event/domain/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_289_accept_team_invite.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Invite | P1: tồn tại trong CSDL khi khóa select_for_update (first() trả về bản ghi invite hợp lệ) → chấp nhận lời mời và xóa invite; P2: không còn tồn tại trong CSDL (first() trả về None) → thoát sớm không tác động | không có (hàm không ném lỗi khi first() là None) |
| User | P1: đối tượng User hợp lệ → được thêm vào team.members và ghi log person=user | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-289-BB-01` | Phân hoạch | invite: P1; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=10).first() trả về locked_invite có team hợp lệ | accept_team_invite(invite=stub(pk=10), user=user) | Trả về None; team.members.add(user), team.save(), team.organiser.log_action('pretalx.invite.orga.accept', person=user, orga=True), locked_invite.delete() đều được gọi | Đúng như kết quả mong đợi | **Pass** |
| `V2-289-BB-02` | Phân hoạch | invite: P2; user: P1 | TeamInvite.objects.select_for_update(of=('self',)).with_team().filter(pk=99).first() trả về None | accept_team_invite(invite=stub(pk=99), user=user) | Trả về None; không gọi add, save, log_action, delete | Đúng như kết quả mong đợi | **Pass** |
