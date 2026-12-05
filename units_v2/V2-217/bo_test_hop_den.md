# Kiểm thử Hộp đen hợp nhất — V2-217 (`ActivityLogMixin.log`)

- **File nguồn:** `src/pretalx/api/views/mixins.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_217_ActivityLogMixin_log.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Request.user | P1: đã đăng nhập (is_anonymous=False) và có quyền self.log_permission trên self.event (has_perm == True) | P2: ẩn danh (is_anonymous=True) → PermissionDenied; P3: đã đăng nhập nhưng không có quyền (has_perm == False) → PermissionDenied |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-217-BB-01` | Phân hoạch | request.user: P1 | user.is_anonymous=False, has_perm trả về True; stub get_object, paginate_queryset, ActivityLogSerializer, get_paginated_response | ActivityLogMixin.log(view_stub, request) | Gọi đúng chuỗi truy vấn logged_actions().select_related("person", "event"), phân trang, serialize và trả về response phân trang | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-02` | Phân hoạch | request.user: P2 | user.is_anonymous=True | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-03` | Phân hoạch | request.user: P3 | user.is_anonymous=False, has_perm trả về False | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |
