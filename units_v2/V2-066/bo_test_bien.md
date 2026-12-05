# U080 · `User.get_permissions_for_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 334–371)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U080_User_get_permissions_for_event.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `team liên quan`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `event_permission_cache[event.pk]`, `is_administrator`, `team.is_reviewer & limit_track_pks`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `team liên quan` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số team: 0, 1, 2 | Xét biên mạnh (OFAT) |
| `event_permission_cache[event.pk]` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `is_administrator` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `team.is_reviewer & limit_track_pks` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U080-BB-05 | Biên | event_permission_cache[event.pk]: P2; is_administrator: P2 (biên số team=0) | user không admin, không team | get_permissions_for_event(E) | Trả set(); cache[E.pk]=={'permissions': set(), 'reviewer_team_pks': set()} | Đúng như kết quả mong đợi | Pass |
| U080-BB-06 | Cận biên | team liên quan: P1; team.is_reviewer & limit_track_pks: P1 (cận biên số team=1) | 1 team all_events không reviewer, permission_set {'can_change_submissions'} | get_permissions_for_event(E) | Trả {'can_change_submissions'}; reviewer_team_pks set() | Đúng như kết quả mong đợi | Pass |
| U080-BB-07 | Cận biên | team.is_reviewer & limit_track_pks: P2 (cận biên số team=2) | 2 team: A reviewer không giới hạn track, B reviewer giới hạn track | get_permissions_for_event(E) | reviewer_team_pks=={'__all__'} (bỏ qua team B) | Đúng như kết quả mong đợi | Pass |
