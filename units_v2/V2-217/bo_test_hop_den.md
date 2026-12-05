# Bộ kiểm thử Hộp đen hợp nhất — V2-217 (`ActivityLogMixin.log`)

- **File nguồn:** `src/pretalx/api/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_217_ActivityLogMixin_log.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đã đăng nhập (is_anonymous=False) và có quyền self.log_permission trên self.event (has_perm == True) | P2: ẩn danh (is_anonymous=True) → PermissionDenied; P3: đã đăng nhập nhưng không có quyền (has_perm == False) → PermissionDenied | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-217-BB-01` | Phân hoạch | request.user: P1 | user.is_anonymous=False, has_perm trả về True; stub get_object, paginate_queryset, ActivityLogSerializer, get_paginated_response | ActivityLogMixin.log(view_stub, request) | Gọi đúng chuỗi truy vấn logged_actions().select_related("person", "event"), phân trang, serialize và trả về response phân trang | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-02` | Phân hoạch | request.user: P2 | user.is_anonymous=True | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |
| `V2-217-BB-03` | Phân hoạch | request.user: P3 | user.is_anonymous=False, has_perm trả về False | ActivityLogMixin.log(view_stub, request) | Ném exceptions.PermissionDenied, không gọi get_object | Đúng như kết quả mong đợi | **Pass** |
