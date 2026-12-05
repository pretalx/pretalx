# V2-298 · `validate_team_has_permission` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/event/validators/team.py` (dòng 17–19)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_298_validate_team_has_permission.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``data``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``data`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng quyền được bật trong 6 trường `TEAM_PERMISSION_FIELDS`: 0, 1, 2, 5, 6 | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-298-BB-04 | Biên | số quyền bật = 0 (`min - 1` hợp lệ) | không có | `validate_team_has_permission({})` | Ném `ValidationError` `"Please pick at least one permission for this team!"` | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-05 | Biên | số quyền bật = 1 (`min` hợp lệ) | không có | `validate_team_has_permission({"can_create_events": True})` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-06 | Cận biên | số quyền bật = 2 (`min + 1`) | không có | `validate_team_has_permission({"can_create_events": True, "can_change_teams": True})` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-07 | Cận biên | số quyền bật = 5 (`max - 1`) | không có | `validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS[:5]})` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
| V2-298-BB-08 | Biên | số quyền bật = 6 (`max`) | không có | `validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS})` | Trả về `None` (hợp lệ) | Đúng như kết quả mong đợi | Pass |
