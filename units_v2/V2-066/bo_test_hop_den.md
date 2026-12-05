# Bộ kiểm thử Hộp đen hợp nhất — V2-066 (`User.get_permissions_for_event`)

- **File nguồn:** `src/pretalx/person/models/user.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_066_User_get_permissions_for_event.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `team liên quan` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số team: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event_permission_cache[event.pk]`, `is_administrator`, `team.is_reviewer & limit_track_pks`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `event_permission_cache[event.pk]` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có 'permissions' → trả cache; P2: không có/không có khóa | - | Không có biên số – chỉ phân hoạch |
| `is_administrator` | str / độ dài (int) | Norm (mặc định hợp lệ) | P1: True (thêm 5 quyền admin); P2: False | - | Không có biên số – chỉ phân hoạch |
| `team liên quan` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: cùng organiser & all_events; P2: cùng organiser & event trong limit_events; P3: organiser khác/không gồm event (loại) | - | số team: 0, 1, 2 |
| `team.is_reviewer & limit_track_pks` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: không reviewer; P2: reviewer không giới hạn track ('__all__'); P3: reviewer có giới hạn track | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U080-BB-01` | Phân hoạch | event_permission_cache[event.pk]: P1 | event_permission_cache {E.pk: {'permissions': {'x'}}} | get_permissions_for_event(E) | Trả {'x'} không truy vấn team | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-02` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P1; team liên quan: P3 | user là administrator; thuộc team của organiser khác với permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả đúng {'can_create_events','can_change_teams','can_change_organiser_settings','can_change_event_settings','can_change_submissions'} (không có 'is_reviewer'); cache reviewer_team_pks == set() | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-03` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P1; team.is_reviewer & limit_track_pks: P2 | team cùng organiser all_events, is_reviewer, limit_track_pks rỗng, permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {'__all__'} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-04` | Phân hoạch | event_permission_cache[event.pk]: P2; is_administrator: P2; team liên quan: P2; team.is_reviewer & limit_track_pks: P3 | team pk=7 cùng organiser, limit_events=[E], is_reviewer, limit_track_pks=[t1], permission_set {'is_reviewer'} | get_permissions_for_event(E) | Trả {'is_reviewer'}; cache reviewer_team_pks == {7} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-05` | Biên | event_permission_cache[event.pk]: P2; is_administrator: P2 (biên số team=0) | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-06` | Cận biên | team liên quan: P1; team.is_reviewer & limit_track_pks: P1 (cận biên số team=1) | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks set() | Đúng như kết quả mong đợi | **Pass** |
| `U080-BB-07` | Cận biên | team.is_reviewer & limit_track_pks: P2 (cận biên số team=2) | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks=={'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | **Pass** |
