# U290 · `TeamMemberDelete.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 289–304)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U290_TeamMemberDelete_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `số warnings`, `kết quả remove_team_member/check_access_permissions`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`số warnings`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| kết quả remove_team_member/check_access_permissions | P1: thành công | P2: ValidationError (mất team có can_change_teams); P3: IntegrityError | không có biên số – chỉ phân hoạch |
| số warnings | P1: 0; P2: >=1 | - | 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U290-BB-01 | kết quả remove_team_member/check_access_permissions: P1; số warnings: P1 | team T có member m và a; còn team khác có can_change_teams; không warning | POST xóa m khỏi T | m không còn trong T; log 'pretalx.team.remove_member'; messages.success 'The member was removed from the team.'; không có warning; redirect action_back_url | Đúng như kết quả mong đợi | Pass |
| U290-BB-02 | số warnings: P2 | check_access_permissions trả [('c1','w1'),('c2','w2'),('c3','w3')] | POST xóa m khỏi T | 3 messages.warning 'w1','w2','w3' theo thứ tự; messages.success; redirect | Đúng như kết quả mong đợi | Pass |
| U290-BB-03 | kết quả remove_team_member/check_access_permissions: P2 | m là thành viên duy nhất của team duy nhất có can_change_teams | POST xóa m | Giao dịch rollback (m vẫn trong team); messages.error chứa thông điệp 'There must be at least one team with the permission to change teams, ...'; redirect action_back_url. Thực tế: messages.success đã được thêm trước khi exception -> người dùng thấy cả success lẫn error, và str(ValidationError) có dạng "['...']" [NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list] | XFAIL (NGHI LỖI: success message không rollback; thông điệp lỗi bị bọc dạng list) | XFAIL |
| U290-BB-04 | kết quả remove_team_member/check_access_permissions: P3 | remove_team_member ném IntegrityError('dup') | POST xóa m | messages.error 'dup'; redirect action_back_url; không có warning | Đúng như kết quả mong đợi | Pass |
