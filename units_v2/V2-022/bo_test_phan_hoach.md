# U024 · `check_access_permissions` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U024_check_access_permissions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Input [organiser, exclude_team] → teams có member (member_count>0)`, `team can_change_teams`, `team can_create_events`, `team can_change_organiser_settings`, `organiser.events / quyền theo event`, `exclude_team`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Input [organiser, exclude_team] → teams có member (member_count>0)`, `team can_change_teams`, `team can_create_events`, `team can_change_organiser_settings`, `organiser.events / quyền theo event`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| Input [organiser, exclude_team] → teams có member (member_count>0) | P1: ≥1 team có member; P2: team 0 member (bị bỏ qua) | - | member_count: 0, 1 |
| exclude_team | P1: None; P2: một team của organiser | - | không có biên số – chỉ phân hoạch |
| team can_change_teams | P1: có ≥1 | P2: không có → ValidationError | số team: 0, 1 |
| team can_create_events | P1: có; P2: không có → warning no_can_create_events | - | 0, 1 |
| team can_change_organiser_settings | P1: có; P2: không → warning no_can_change_organiser_settings | - | 0, 1 |
| organiser.events / quyền theo event | P1: không event; P2: mọi event có team (all_events hoặc limit_events) có can_change_event_settings; P3: event có team truy cập nhưng không team nào can_change_event_settings → warning | P4: event không có team nào truy cập → ValidationError | số event: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U024-BB-01 | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P2 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); 1 event E | organiser, exclude_team=None | Trả về [] (không warning, không lỗi) | Đúng như kết quả mong đợi | Pass |
| U024-BB-02 | teams có member (member_count>0): P1; exclude_team: P2; team can_change_teams: P1; team can_create_events: P2; team can_change_organiser_settings: P2; organiser.events / quyền theo event: P1 | organiser không có event; T(member=1, all_events=True, can_change_teams=True, can_create_events=False, can_change_organiser_settings=False); T2(member=1, đủ mọi quyền) | organiser, exclude_team=T2 | [('no_can_create_events','Nobody on your teams has the permission to create new events.'), ('no_can_change_organiser_settings','Nobody on your teams has the permission to change organiser-level settings.')] | Đúng như kết quả mong đợi | Pass |
| U024-BB-03 | teams có member (member_count>0): P2; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P3 | T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=False); T0(member=0, all_events=True, đủ mọi quyền kể cả can_change_event_settings); event E name='Conf' | organiser, exclude_team=None | [('no_can_change_event_settings','Nobody on your teams has the permissions to change settings for the event Conf')] (T0 bị bỏ qua vì 0 member) | Đúng như kết quả mong đợi | Pass |
| U024-BB-04 | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P2 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True, all_events=True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | Pass |
| U024-BB-05 | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P4 | T(member=1, all_events=False, limit_events=[], đủ quyền khác); event E name='Conf' | organiser | ValidationError 'There must be at least one team with access to every event. Currently, nobody has access to Conf.' | Đúng như kết quả mong đợi | Pass |
