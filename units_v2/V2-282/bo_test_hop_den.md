# Kiểm thử Hộp đen hợp nhất — V2-282 (`has_event_access_perm`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_282_has_event_access_perm.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user (quyền has_perm) | P1: có quyền (has_perm trả về True) → trả về True; P2: không có quyền (has_perm trả về False) → kiểm tra get_event_access_user(request) | không có |
| Request (trạng thái get_event_access_user(request), khi request.user không có quyền) | P1: trả về user có quyền → True; P2: trả về user không có quyền → False; P3: trả về None → False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-282-BB-01` | Phân hoạch | request.user: P1 | request.user.has_perm trả về True | has_event_access_perm(request, 'event.view', obj) | Trả về True, không gọi get_event_access_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-02` | Phân hoạch | request.user: P2; get_event_access_user: P1 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=True | has_event_access_perm(request, 'event.view', obj) | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-03` | Phân hoạch | request.user: P2; get_event_access_user: P2 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=False | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-04` | Phân hoạch | request.user: P2; get_event_access_user: P3 | request.user.has_perm trả về False; get_event_access_user trả về None | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |
