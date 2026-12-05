# Bộ kiểm thử Hộp đen hợp nhất — V2-298 (`validate_team_has_permission`)

- **File nguồn:** `src/pretalx/event/validators/team.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_298_validate_team_has_permission.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số lượng quyền được bật trong 6 trường `TEAM_PERMISSION_FIELDS`: 0, 1, 2, 5, 6.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: có ít nhất 1 trường trong TEAM_PERMISSION_FIELDS mang giá trị truthy (True) → hợp lệ (None) | P2: tất cả trường trong TEAM_PERMISSION_FIELDS đều False → ValidationError; P3: data rỗng {} hoặc chỉ có khóa không thuộc TEAM_PERMISSION_FIELDS → ValidationError | số lượng quyền được bật trong 6 trường `TEAM_PERMISSION_FIELDS`: 0, 1, 2, 5, 6 |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-298-BB-01` | Phân hoạch | data: P1 | không có | validate_team_has_permission({'is_reviewer': True, 'can_create_events': False}) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-02` | Phân hoạch | data: P2 | không có | validate_team_has_permission({f: False for f in TEAM_PERMISSION_FIELDS}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-03` | Phân hoạch | data: P3 | không có | validate_team_has_permission({'name': 'Reviewers'}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-04` | Biên | số quyền bật = 0 (min - 1 hợp lệ) | không có | validate_team_has_permission({}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-05` | Biên | số quyền bật = 1 (min hợp lệ) | không có | validate_team_has_permission({'can_create_events': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-06` | Cận biên | số quyền bật = 2 (min + 1) | không có | validate_team_has_permission({'can_create_events': True, 'can_change_teams': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-07` | Cận biên | số quyền bật = 5 (max - 1) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS[:5]}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-08` | Biên | số quyền bật = 6 (max) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
