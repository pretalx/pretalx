# Kiểm thử Hộp đen hợp nhất — V2-297 (`can_change_event_settings`)

- **File nguồn:** `src/pretalx/event/rules.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_297_can_change_event_settings.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| User | P1: đã xác thực (is_anonymous=False) và có quyền nhóm → True; P2: đã xác thực nhưng không có quyền nhóm → False | P3: None → False; P4: ẩn danh (is_anonymous=True) → False |
| Obj | P1: đối tượng truthy có obj.event truthy → kiểm tra quyền qua check_team_permission | P2: None → False; P3: đối tượng không có thuộc tính event hoặc obj.event=None → False |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-297-BB-01` | Phân hoạch | user: P1; obj: P1 | check_team_permission trả về True | can_change_event_settings(user=auth_user, obj=stub(event=ev)) | True (gọi check_team_permission(auth_user, ev, 'can_change_event_settings')) | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-02` | Phân hoạch | user: P2; obj: P1 | check_team_permission trả về False | can_change_event_settings(user=auth_user, obj=stub(event=ev)) | False | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-03` | Phân hoạch | user: P3 (None); obj: P1 | stub check_team_permission | can_change_event_settings(user=None, obj=stub(event=ev)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-04` | Phân hoạch | user: P4 (is_anonymous=True); obj: P1 | stub check_team_permission | can_change_event_settings(user=anon_user, obj=stub(event=ev)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-05` | Phân hoạch | user: P1; obj: P2 (None) | stub check_team_permission | can_change_event_settings(user=auth_user, obj=None) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
| `V2-297-BB-06` | Phân hoạch | user: P1; obj: P3 (event=None) | stub check_team_permission | can_change_event_settings(user=auth_user, obj=stub(event=None)) | False; không gọi check_team_permission | Đúng như kết quả mong đợi | **Pass** |
