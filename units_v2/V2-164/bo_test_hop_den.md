# Bộ kiểm thử Hộp đen hợp nhất — V2-164 (`CRUDView.dispatch`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_164_CRUDView_dispatch.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.is_generic`, `self.has_permission(...)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.is_generic` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: False → tải self.object = self.get_object(); P2: True → không gọi get_object() | Không có | không có biên (bool) |
| `self.has_permission(...)` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: True → gọi super().dispatch(request, *args, **kwargs); P2: False → trả về self.permission_denied() | Không có | không có biên (bool) |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-164-BB-01` | Phân hoạch | is_generic: P2 (True); has_permission: P1 (True) | is_generic=True, has_permission -> True | view.dispatch(request, pk=1) | Không gọi get_object(), gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-02` | Phân hoạch | is_generic: P1 (False); has_permission: P1 (True) | is_generic=False, get_object -> obj, has_permission -> True | view.dispatch(request, pk=1) | Gán view.object = obj, gọi super().dispatch(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-03` | Phân hoạch | is_generic: P2 (True); has_permission: P2 (False) | is_generic=True, has_permission -> False | view.dispatch(request) | Không gọi get_object(), không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |
| `V2-164-BB-04` | Phân hoạch | is_generic: P1 (False); has_permission: P2 (False) | is_generic=False, get_object -> obj, has_permission -> False | view.dispatch(request) | Gán view.object = obj, không gọi super().dispatch, trả về permission_denied() | Đúng như kết quả mong đợi | **Pass** |
