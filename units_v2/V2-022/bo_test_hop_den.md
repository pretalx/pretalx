# Bộ kiểm thử Hộp đen hợp nhất — V2-022 (`check_access_permissions`)

- **File nguồn:** `src/pretalx/event/validators/organiser.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_022_check_access_permissions.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `Input [organiser, exclude_team] → teams có member (member_count>0)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: member_count: 0, 1.
  - `team can_change_teams` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số team: 0, 1.
  - `team can_create_events` — Kiểu/bước: `int / miền có thứ tự (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
  - `team can_change_organiser_settings` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0, 1.
  - `organiser.events / quyền theo event` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số event: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `exclude_team`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `Input [organiser, exclude_team] → teams có member (member_count>0)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: ≥1 team có member; P2: team 0 member (bị bỏ qua) | - | member_count: 0, 1 |
| `exclude_team` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: một team của organiser | - | Không có biên số – chỉ phân hoạch |
| `team can_change_teams` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có ≥1 | P2: không có → ValidationError | số team: 0, 1 |
| `team can_create_events` | int / miền có thứ tự (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có; P2: không có → warning no_can_create_events | - | 0, 1 |
| `team can_change_organiser_settings` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có; P2: không → warning no_can_change_organiser_settings | - | 0, 1 |
| `organiser.events / quyền theo event` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: không event; P2: mọi event có team (all_events hoặc limit_events) có can_change_event_settings; P3: event có team truy cập nhưng không team nào can_change_event_settings → warning | P4: event không có team nào truy cập → ValidationError | số event: 0, 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U024-BB-01` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P2 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); 1 event E | organiser, exclude_team=None | Trả về [] (không warning, không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-02` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P2; team can_change_teams: P1; team can_create_events: P2; team can_change_organiser_settings: P2; organiser.events / quyền theo event: P1 | organiser không có event; T(member=1, all_events=True, can_change_teams=True, can_create_events=False, can_change_organiser_settings=False); T2(member=1, đủ mọi quyền) | organiser, exclude_team=T2 | [('no_can_create_events','Nobody on your teams has the permission to create new events.'), ('no_can_change_organiser_settings','Nobody on your teams has the permission to change organiser-level settings.')] | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-03` | Phân hoạch | teams có member (member_count>0): P2; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P3 | T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=False); T0(member=0, all_events=True, đủ mọi quyền kể cả can_change_event_settings); event E name='Conf' | organiser, exclude_team=None | [('no_can_change_event_settings','Nobody on your teams has the permissions to change settings for the event Conf')] (T0 bị bỏ qua vì 0 member) | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-04` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P2 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True, all_events=True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-05` | Phân hoạch | teams có member (member_count>0): P1; exclude_team: P1; team can_change_teams: P1; team can_create_events: P1; team can_change_organiser_settings: P1; organiser.events / quyền theo event: P4 | T(member=1, all_events=False, limit_events=[], đủ quyền khác); event E name='Conf' | organiser | ValidationError 'There must be at least one team with access to every event. Currently, nobody has access to Conf.' | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-06` | Biên | events: 0 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); không event | organiser | [] | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-07` | Biên | can_change_teams: 0 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-08` | Biên | member_count: 0 | team T có đủ quyền nhưng 0 member | organiser | ValidationError (can_change_teams) vì T bị loại | Đúng như kết quả mong đợi | **Pass** |
| `U024-BB-09` | Cận biên | events: 2, event thứ 2 không ai truy cập | T(all_events=False, limit_events=[E1]); E1, E2 | organiser | ValidationError nhắc tên E2 | Đúng như kết quả mong đợi | **Pass** |
