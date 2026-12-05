# U080 · `User.get_permissions_for_event` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U080_User_get_permissions_for_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `team liên quan`, `event_permission_cache[event.pk]`, `is_administrator`, `team.is_reviewer & limit_track_pks`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`team liên quan`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| event_permission_cache[event.pk] | P1: có 'permissions' → trả cache; P2: không có/không có khóa | - | không có biên số – chỉ phân hoạch |
| is_administrator | P1: True (thêm 5 quyền admin); P2: False | - | không có biên số – chỉ phân hoạch |
| team liên quan | P1: cùng organiser & all_events; P2: cùng organiser & event trong limit_events; P3: organiser khác/không gồm event (loại) | - | số team: 0, 1, 2 |
| team.is_reviewer & limit_track_pks | P1: không reviewer; P2: reviewer không giới hạn track ('__all__'); P3: reviewer có giới hạn track | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U080-BB-01 | event_permission_cache[event.pk]: P1 | event_permission_cache {E.pk: {'permissions': {'x'}}} | get_permissions_for_event(E) | Trả {'x'} không truy vấn team | Đúng như kết quả mong đợi | Pass |
| U080-BB-02 | event_permission_cache[event.pk]: P2; is_administrator: P1; team liên quan: P3 | user là administrator; thuộc team của organiser khác với permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả đúng {'can_create_events','can_change_teams','can_change_organiser_settings','can_change_event_settings','can_change_submissions'} (không có 'is_reviewer'); cache reviewer_team_pks == set() | Đúng như kết quả mong đợi | Pass |
| U080-BB-03 | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P1; team.is_reviewer & limit_track_pks: P2 | team cùng organiser all_events, is_reviewer, limit_track_pks rỗng, permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {'__all__'} | Đúng như kết quả mong đợi | Pass |
| U080-BB-04 | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P2; team.is_reviewer & limit_track_pks: P3 | team pk=7 cùng organiser, limit_events=[E], is_reviewer, limit_track_pks=[t1], permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {7} | Đúng như kết quả mong đợi | Pass |
