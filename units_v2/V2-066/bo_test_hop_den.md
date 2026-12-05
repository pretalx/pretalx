# Kiểm thử Hộp đen hợp nhất — V2-066 (`User.get_permissions_for_event`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Team liên quan | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số team: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Event_permission_cache[event.pk], Is_administrator, Team.is_reviewer & limit_track_pks.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Event_permission_cache[event.pk] | P1: có 'permissions' → trả cache; P2: không có/không có khóa | — |
| Is_administrator | P1: True (thêm 5 quyền admin); P2: False | — |
| Team liên quan | P1: cùng organiser & all_events; P2: cùng organiser & event trong limit_events; P3: organiser khác/không gồm event (loại) | — |
| Team.is_reviewer & limit_track_pks | P1: không reviewer; P2: reviewer không giới hạn track ('__all__'); P3: reviewer có giới hạn track | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U080-BB-01` | Phân hoạch | event_permission_cache[event.pk]: P1 | event_permission_cache {E.pk: {'permissions': {'x'}}} | get_permissions_for_event(E) | Trả {'x'} không truy vấn team | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-02` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P1; team liên quan: P3 | user là administrator; thuộc team của organiser khác với permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả đúng {'can_create_events','can_change_teams','can_change_organiser_settings','can_change_event_settings','can_change_submissions'} (không có 'is_reviewer'); cache reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-03` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P1; team.is_reviewer & limit_track_pks: P2 | team cùng organiser all_events, is_reviewer, limit_track_pks rỗng, permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {'__all__'} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-04` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P2; team.is_reviewer & limit_track_pks: P3 | team pk=7 cùng organiser, limit_events=[E], is_reviewer, limit_track_pks=[t1], permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {7} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-05` | Biên | event_permission_cache[event.pk]: P2; is_administrator: P2 (biên số team=0) | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-06` | Cận biên | team liên quan: P1; team.is_reviewer & limit_track_pks: P1 (cận biên số team=1) | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks set() | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-07` | Cận biên | team.is_reviewer & limit_track_pks: P2 (cận biên số team=2) | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks=={'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | **Pass** |
