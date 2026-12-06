# Kiểm thử Hộp đen hợp nhất — V2-022 (`check_access_permissions`)

- **File nguồn:** `src/pretalx/event/validators/organiser.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_022_check_access_permissions.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số thành viên trong nhóm (member_count) | Số lượng phần tử (bước nhảy 1) | 2 thành viên | 0, 1 thành viên (không thể < 0; >0 mới được tính) |
| Số nhóm có quyền đổi nhóm (can_change_teams) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 báo lỗi) |
| Số nhóm có quyền tạo sự kiện (can_create_events) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 cảnh báo) |
| Số nhóm có quyền sửa cài đặt đơn vị (can_change_organiser_settings) | Số lượng phần tử (bước nhảy 1) | 2 nhóm | 0, 1 nhóm (không thể < 0; 0 cảnh báo) |
| Số sự kiện của đơn vị (organiser.events) | Số lượng phần tử (bước nhảy 1) | 2 sự kiện | 0, 1, 2 sự kiện (không thể < 0) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Nhóm bị loại trừ (exclude_team), Quyền truy cập sự kiện của nhóm.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Số thành viên trong nhóm (member_count) | P1: có từ 1 thành viên trở lên; P2: nhóm 0 thành viên (bị bỏ qua) | — |
| Nhóm bị loại trừ (exclude_team) | P1: không loại trừ (None); P2: chỉ định một nhóm của đơn vị | — |
| Số nhóm có quyền đổi nhóm (can_change_teams) | P1: có từ 1 nhóm trở lên | P2: 0 nhóm → ValidationError |
| Số nhóm có quyền tạo sự kiện (can_create_events) | P1: có từ 1 nhóm trở lên; P2: 0 nhóm → cảnh báo no_can_create_events | — |
| Số nhóm có quyền sửa cài đặt đơn vị (can_change_organiser_settings) | P1: có từ 1 nhóm trở lên; P2: 0 nhóm → cảnh báo no_can_change_organiser_settings | — |
| Số sự kiện của đơn vị (organiser.events) | P1: 0 sự kiện; P2: có từ 1 sự kiện trở lên | — |
| Quyền truy cập sự kiện của nhóm | P1: mọi sự kiện có nhóm truy cập và có quyền sửa cài đặt; P2: sự kiện có nhóm truy cập nhưng không có quyền sửa cài đặt → cảnh báo | P3: sự kiện không có nhóm nào truy cập → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-022-BB-01` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P2 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); 1 event E | organiser, exclude_team=None | Trả về [] (không warning, không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-02` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P2; team can_change_teams: P1; team can_create_events: P2; team can_change_organiser_settings: P2; organiser.events / quyền theo event: P1 | organiser không có event; T(member=1, all_events=True, can_change_teams=True, can_create_events=False, can_change_organiser_settings=False); T2(member=1, đủ mọi quyền) | organiser, exclude_team=T2 | [('no_can_create_events','Nobody on your teams has the permission to create new events.'), ('no_can_change_organiser_settings','Nobody on your teams has the permission to change organiser-level settings.')] | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-03` | Phân hoạch | teams có member (member_count>0): P2; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P3 | T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=False); T0(member=0, all_events=True, đủ mọi quyền kể cả can_change_event_settings); event E name='Conf' | organiser, exclude_team=None | [('no_can_change_event_settings','Nobody on your teams has the permissions to change settings for the event Conf')] (T0 bị bỏ qua vì 0 member) | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-04` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P2 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True, all_events=True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-05` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P4 | T(member=1, all_events=False, limit_events=[], đủ quyền khác); event E name='Conf' | organiser | ValidationError 'There must be at least one team with access to every event. Currently, nobody has access to Conf.' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-06` | Biên | events: 0 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); không event | organiser | [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-07` | Biên | can_change_teams: 0 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-08` | Biên | member_count: 0 | team T có đủ quyền nhưng 0 member | organiser | ValidationError (can_change_teams) vì T bị loại | Đúng như kết quả mong đợi | **Pass** |
| `V2-022-BB-09` | Cận biên | events: 2, event thứ 2 không ai truy cập | T(all_events=False, limit_events=[E1]); E1, E2 | organiser | ValidationError nhắc tên E2 | Đúng như kết quả mong đợi | **Pass** |
