# Kiểm thử Hộp đen hợp nhất — V2-298 (`validate_team_has_permission`)

- **File nguồn:** `src/pretalx/event/validators/team.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_298_validate_team_has_permission.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Data | int / số lượng phần tử (ε = 1) | mức bình thường giữa vùng hợp lệ | số lượng quyền được bật trong 6 trường `TEAM_PERMISSION_FIELDS`: 0, 1, 2, 5, 6 |

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Data | P1: có ít nhất 1 trường trong TEAM_PERMISSION_FIELDS mang giá trị truthy (True) → hợp lệ (None) | P2: tất cả trường trong TEAM_PERMISSION_FIELDS đều False → ValidationError; P3: data rỗng {} hoặc chỉ có khóa không thuộc TEAM_PERMISSION_FIELDS → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-298-BB-01` | Phân hoạch | data: P1 | không có | validate_team_has_permission({'is_reviewer': True, 'can_create_events': False}) | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-02` | Phân hoạch | data: P2 | không có | validate_team_has_permission({f: False for f in TEAM_PERMISSION_FIELDS}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-03` | Phân hoạch | data: P3 | không có | validate_team_has_permission({'name': 'Reviewers'}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-04` | Biên | số quyền bật = 0 (min - 1 hợp lệ) | không có | validate_team_has_permission({}) | Ném ValidationError 'Please pick at least one permission for this team!' | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-05` | Biên | số quyền bật = 1 (min hợp lệ) | không có | validate_team_has_permission({'can_create_events': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-06` | Cận biên | số quyền bật = 2 (min + 1) | không có | validate_team_has_permission({'can_create_events': True, 'can_change_teams': True}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-07` | Cận biên | số quyền bật = 5 (max - 1) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS[:5]}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
| `V2-298-BB-08` | Biên | số quyền bật = 6 (max) | không có | validate_team_has_permission({f: True for f in TEAM_PERMISSION_FIELDS}) | Trả về None (hợp lệ) | Đúng như kết quả mong đợi | **Pass** |
