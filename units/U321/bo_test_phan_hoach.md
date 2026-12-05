# U321 · `TeamViewSet.invite` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/team.py` (dòng 107–121)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U321_TeamViewSet_invite.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| request.data['email'] | P1: email hợp lệ chưa là thành viên/chưa mời | P2: thiếu/sai định dạng; P3: đã là thành viên (iexact); P4: đã được mời (iexact) | không có biên số – chỉ phân hoạch |
| Input [self, request] → team (get_object) | P1: tồn tại | P2: không tồn tại | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U321-BB-01 | email: P1; team: P1 | Team T của organiser; user admin organiser | POST /teams/<T>/invite/ {'email':'new@example.com'} | 201; body TeamInviteSerializer (email='new@example.com'); TeamInvite được tạo; mail mời được gửi | Đúng như kết quả mong đợi | Pass |
| U321-BB-02 | email: P2 | như trên | {'email':'not-an-email'} | 400 lỗi ở 'email'; không tạo invite | Đúng như kết quả mong đợi | Pass |
| U321-BB-03 | email: P3 | member@example.com đã trong team | {'email':'MEMBER@example.com'} | 400 ['This user is already a member of the team.'] | Đúng như kết quả mong đợi | Pass |
| U321-BB-04 | email: P4 | invited@example.com đã có invite | {'email':'invited@example.com'} | 400 ['This user has already been invited to the team.'] | Đúng như kết quả mong đợi | Pass |
| U321-BB-05 | team: P2 | User admin organiser | POST /teams/999999/invite/ {'email':'new@example.com'} | 404 | Đúng như kết quả mong đợi | Pass |
