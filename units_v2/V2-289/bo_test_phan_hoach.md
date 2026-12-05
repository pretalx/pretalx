# V2-289 · `accept_team_invite` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/domain/team.py` (dòng 69–83)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_289_accept_team_invite.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``invite``, ``user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `invite` | P1: tồn tại trong CSDL khi khóa `select_for_update` (`first()` trả về bản ghi invite hợp lệ) → chấp nhận lời mời và xóa invite; P2: không còn tồn tại trong CSDL (`first()` trả về `None`) → thoát sớm không tác động | không có (hàm không ném lỗi khi `first()` là `None`) | không có biên số – chỉ phân hoạch |
| `user` | P1: đối tượng `User` hợp lệ → được thêm vào `team.members` và ghi log `person=user` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-289-BB-01 | invite: P1; user: P1 | `TeamInvite.objects.select_for_update(of=("self",)).with_team().filter(pk=10).first()` trả về `locked_invite` có `team` hợp lệ | `accept_team_invite(invite=stub(pk=10), user=user)` | Trả về `None`; `team.members.add(user)`, `team.save()`, `team.organiser.log_action("pretalx.invite.orga.accept", person=user, orga=True)`, `locked_invite.delete()` đều được gọi | Đúng như kết quả mong đợi | Pass |
| V2-289-BB-02 | invite: P2; user: P1 | `TeamInvite.objects.select_for_update(of=("self",)).with_team().filter(pk=99).first()` trả về `None` | `accept_team_invite(invite=stub(pk=99), user=user)` | Trả về `None`; không gọi `add`, `save`, `log_action`, `delete` | Đúng như kết quả mong đợi | Pass |
