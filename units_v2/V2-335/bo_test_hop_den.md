# Bộ kiểm thử Hộp đen hợp nhất — V2-335 (`EventWizard.dispatch`)

- **File nguồn:** `src/pretalx/orga/views/event.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_335_EventWizard_dispatch.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.has_permission()`, `self.organisers.exists()`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.has_permission()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (có quyền); P2: False (không có quyền) | không có | không có biên số – chỉ phân hoạch |
| `self.organisers.exists()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (có ít nhất 1 organiser); P2: False (không có organiser nào) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-335-BB-01` | Phân hoạch | has_permission: P1 (True); organisers.exists: P2 (False) | has_permission() trả True, organisers.exists() trả False | view.dispatch(request) | Ném PermissionDenied, không gọi super().dispatch | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-02` | Phân hoạch | has_permission: P1 (True); organisers.exists: P1 (True) | has_permission() trả True, organisers.exists() trả True, stub super().dispatch | view.dispatch(request) | Không ném lỗi, trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |
| `V2-335-BB-03` | Phân hoạch | has_permission: P2 (False); organisers.exists: P2 (False) | has_permission() trả False, organisers.exists() trả False, stub super().dispatch | view.dispatch(request) | Không ném PermissionDenied (ngắn mạch and), trả về kết quả super().dispatch(request) | Đúng như kết quả mong đợi | **Pass** |
