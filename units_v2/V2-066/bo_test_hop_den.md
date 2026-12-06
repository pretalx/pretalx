# Kiểm thử Hộp đen hợp nhất — V2-066 (`User.get_permissions_for_event`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số nhóm áp dụng cho sự kiện | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Bộ nhớ đệm quyền sự kiện (`event_permission_cache`), Quyền quản trị viên (`is_administrator`), Phạm vi sự kiện của nhóm (`all_events`), Quyền duyệt bài của nhóm (`is_reviewer`), Giới hạn chủ đề duyệt bài (`limit_track_pks`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Bộ nhớ đệm quyền sự kiện (event_permission_cache) | P1: đã có khóa 'permissions' → trả từ cache; P2: chưa có khóa 'permissions' | — |
| Quyền quản trị viên (is_administrator) | P1: True (thêm 5 quyền quản trị); P2: False | — |
| Số nhóm áp dụng cho sự kiện | P1: 0 nhóm (rỗng); P2: từ 1 nhóm trở lên | — |
| Phạm vi sự kiện của nhóm (all_events) | P1: cùng tổ chức và áp dụng mọi sự kiện; P2: cùng tổ chức và chứa sự kiện trong limit_event_pks; P3: khác tổ chức hoặc không chứa sự kiện (bị loại) | — |
| Quyền duyệt bài của nhóm (is_reviewer) | P1: True (nhóm duyệt bài); P2: False (không phải nhóm duyệt bài) | — |
| Giới hạn chủ đề duyệt bài (limit_track_pks) | P1: rỗng (duyệt mọi chủ đề → '__all__'); P2: có ít nhất 1 chủ đề giới hạn | — |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-066-BB-01` | Phân hoạch | event_permission_cache: P1 | event_permission_cache {E.pk: {'permissions': {'x'}}} | get_permissions_for_event(E) | Trả {'x'} không truy vấn team | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-02` | Phân hoạch | event_permission_cache: P2; is_administrator: P1; Phạm vi sự kiện của nhóm: P3 | user là administrator; thuộc team của organiser khác với permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả đúng {'can_create_events','can_change_teams','can_change_organiser_settings','can_change_event_settings','can_change_submissions'} (không có 'is_reviewer'); cache reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-03` | Phân hoạch | event_permission_cache: P2; is_administrator: P2; Phạm vi sự kiện: P1; is_reviewer: P1; limit_track_pks: P1 | team cùng organiser all_events, is_reviewer=True, limit_track_pks rỗng | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {'__all__'} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-04` | Phân hoạch | event_permission_cache: P2; is_administrator: P2; Phạm vi sự kiện: P2; is_reviewer: P1; limit_track_pks: P2 | team cùng organiser, limit_events=[E], is_reviewer=True, limit_track_pks=[t1] | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {team.pk} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-05` | Biên | Số nhóm áp dụng cho sự kiện = 0 | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-06` | Cận biên | Số nhóm áp dụng cho sự kiện = 1; is_reviewer: P2 | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-066-BB-07` | Cận biên | Số nhóm áp dụng cho sự kiện = 2; limit_track_pks: P1 và P2 | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks == {'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | **Pass** |
