# Bộ kiểm thử Hộp đen hợp nhất — V2-282 (`has_event_access_perm`)

- **File nguồn:** `src/pretalx/common/views/mixins.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_282_has_event_access_perm.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `request.user (quyền has_perm)`, `request (trạng thái get_event_access_user(request), khi request.user không có quyền)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `request.user (quyền has_perm)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có quyền (has_perm trả về True) → trả về True; P2: không có quyền (has_perm trả về False) → kiểm tra get_event_access_user(request) | không có | không có biên số – chỉ phân hoạch |
| `request (trạng thái get_event_access_user(request), khi request.user không có quyền)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: trả về user có quyền → True; P2: trả về user không có quyền → False; P3: trả về None → False | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-282-BB-01` | Phân hoạch | request.user: P1 | request.user.has_perm trả về True | has_event_access_perm(request, 'event.view', obj) | Trả về True, không gọi get_event_access_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-02` | Phân hoạch | request.user: P2; get_event_access_user: P1 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=True | has_event_access_perm(request, 'event.view', obj) | Trả về True | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-03` | Phân hoạch | request.user: P2; get_event_access_user: P2 | request.user.has_perm trả về False; get_event_access_user trả về user có has_perm=False | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |
| `V2-282-BB-04` | Phân hoạch | request.user: P2; get_event_access_user: P3 | request.user.has_perm trả về False; get_event_access_user trả về None | has_event_access_perm(request, 'event.view', obj) | Trả về False | Đúng như kết quả mong đợi | **Pass** |
