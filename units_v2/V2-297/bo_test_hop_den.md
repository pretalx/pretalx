# Bộ kiểm thử Hộp đen hợp nhất — V2-297 (`can_change_event_settings`)

- **File nguồn:** `src/pretalx/event/rules.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_297_can_change_event_settings.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user`, `obj`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đã xác thực (is_anonymous=False) và có quyền nhóm → True; P2: đã xác thực nhưng không có quyền nhóm → False | P3: None → False; P4: ẩn danh (is_anonymous=True) → False | không có biên số – chỉ phân hoạch |
| `obj` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng truthy có obj.event truthy → kiểm tra quyền qua check_team_permission | P2: None → False; P3: đối tượng không có thuộc tính event hoặc obj.event=None → False | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-297-BB-01` | Phân hoạch | user: P1; obj: P1 | check_team_permission trả về True | can_change_event_settings(user=auth_user, obj=stub(event=ev)) | True (gọi check_team_permission(auth_user, ev, 'can_change_event_settings')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-02` | Phân hoạch | user: P2; obj: P1 | check_team_permission trả về False | can_change_event_settings(user=auth_user, obj=stub(event=ev)) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-03` | Phân hoạch | user: P3 (None); obj: P1 | stub check_team_permission | can_change_event_settings(user=None, obj=stub(event=ev)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-04` | Phân hoạch | user: P4 (is_anonymous=True); obj: P1 | stub check_team_permission | can_change_event_settings(user=anon_user, obj=stub(event=ev)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-05` | Phân hoạch | user: P1; obj: P2 (None) | stub check_team_permission | can_change_event_settings(user=auth_user, obj=None) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-06` | Phân hoạch | user: P1; obj: P3 (event=None) | stub check_team_permission | can_change_event_settings(user=auth_user, obj=stub(event=None)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
