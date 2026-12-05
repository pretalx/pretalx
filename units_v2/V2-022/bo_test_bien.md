# U024 · `check_access_permissions` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/organiser.py` (dòng 9–74)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U024_check_access_permissions.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `Input [organiser, exclude_team] → teams có member (member_count>0)`, `team can_change_teams`, `team can_create_events`, `team can_change_organiser_settings`, `organiser.events / quyền theo event`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `exclude_team`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `Input [organiser, exclude_team] → teams có member (member_count>0)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | member_count: 0, 1 | Xét biên mạnh (OFAT) |
| `team can_change_teams` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số team: 0, 1 | Xét biên mạnh (OFAT) |
| `team can_create_events` | int / miền có thứ tự (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1 | Xét biên mạnh (OFAT) |
| `team can_change_organiser_settings` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | 0, 1 | Xét biên mạnh (OFAT) |
| `organiser.events / quyền theo event` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số event: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `exclude_team` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U024-BB-06 | Biên | events: 0 | organiser có 1 team T(member=1, all_events=True, can_change_teams=True, can_create_events=True, can_change_organiser_settings=True, can_change_event_settings=True); không event | organiser | [] | Đúng như kết quả mong đợi | Pass |
| U024-BB-07 | Biên | can_change_teams: 0 | chỉ 1 team member=1, can_change_teams=False, các quyền khác True | organiser | ValidationError 'There must be at least one team with the permission to change teams, ...' | Đúng như kết quả mong đợi | Pass |
| U024-BB-08 | Biên | member_count: 0 | team T có đủ quyền nhưng 0 member | organiser | ValidationError (can_change_teams) vì T bị loại | Đúng như kết quả mong đợi | Pass |
| U024-BB-09 | Cận biên | events: 2, event thứ 2 không ai truy cập | T(all_events=False, limit_events=[E1]); E1, E2 | organiser | ValidationError nhắc tên E2 | Đúng như kết quả mong đợi | Pass |
