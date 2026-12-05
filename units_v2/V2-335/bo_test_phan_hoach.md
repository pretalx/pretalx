# V2-335 · `EventWizard.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/event.py` (dòng 615–618)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_335_EventWizard_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.has_permission()``, ``self.organisers.exists()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.has_permission()` | P1: `True` (có quyền); P2: `False` (không có quyền) | không có | không có biên số – chỉ phân hoạch |
| `self.organisers.exists()` | P1: `True` (có ít nhất 1 organiser); P2: `False` (không có organiser nào) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-335-BB-01 | `has_permission`: P1 (`True`); `organisers.exists`: P2 (`False`) | `has_permission()` trả `True`, `organisers.exists()` trả `False` | `view.dispatch(request)` | Ném `PermissionDenied`, không gọi `super().dispatch` | Đúng như kết quả mong đợi | Pass |
| V2-335-BB-02 | `has_permission`: P1 (`True`); `organisers.exists`: P1 (`True`) | `has_permission()` trả `True`, `organisers.exists()` trả `True`, stub `super().dispatch` | `view.dispatch(request)` | Không ném lỗi, trả về kết quả `super().dispatch(request)` | Đúng như kết quả mong đợi | Pass |
| V2-335-BB-03 | `has_permission`: P2 (`False`); `organisers.exists`: P2 (`False`) | `has_permission()` trả `False`, `organisers.exists()` trả `False`, stub `super().dispatch` | `view.dispatch(request)` | Không ném `PermissionDenied` (ngắn mạch `and`), trả về kết quả `super().dispatch(request)` | Đúng như kết quả mong đợi | Pass |
