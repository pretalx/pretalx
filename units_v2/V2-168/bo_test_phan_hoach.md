# V2-168 · `create_team_invite` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/team.py` (dòng 58–65)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_168_create_team_invite.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``email` so với `team.members` & `team.invites``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `email` so với `team.members` & `team.invites` | P1: chưa là thành viên và chưa được mời → tạo `TeamInvite`, gọi `send_team_invite(invite)` và trả về `invite` | P2: đã tồn tại trong `team.members` (so khớp `email__iexact`) → `ValidationError`; P3: chưa là thành viên nhưng đã tồn tại trong `team.invites` (so khớp `email__iexact`) → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-168-BB-01 | `email`: P2 | `team.members` có `alice@example.com` | `create_team_invite(team=team, email="ALICE@example.com")` | Ném `ValidationError("This user is already a member of the team.")`, không gọi `TeamInvite.objects.create` và `send_team_invite` | Đúng như kết quả mong đợi | Pass |
| V2-168-BB-02 | `email`: P3 | `team.members` không có `bob@example.com`; `team.invites` đã có `bob@example.com` | `create_team_invite(team=team, email="Bob@example.com")` | Ném `ValidationError("This user has already been invited to the team.")`, không gọi `TeamInvite.objects.create` và `send_team_invite` | Đúng như kết quả mong đợi | Pass |
| V2-168-BB-03 | `email`: P1 | `team.members` và `team.invites` đều không có `new@example.com` | `create_team_invite(team=team, email="new@example.com")` | Tạo `invite` qua `TeamInvite.objects.create(team=team, email="new@example.com")`, gọi `send_team_invite(invite)` và trả về `invite` | Đúng như kết quả mong đợi | Pass |
