# V2-164 · `CRUDView.dispatch` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 353–358)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_164_CRUDView_dispatch.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.is_generic``, ``self.has_permission(...)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.is_generic` | P1: `False` → tải `self.object = self.get_object()`; P2: `True` → không gọi `self.get_object()` | Không có | không có biên (`bool`) |
| `self.has_permission(...)` | P1: `True` → chuyển tiếp `super().dispatch(request, *args, **kwargs)`; P2: `False` → trả về `self.permission_denied()` | Không có | không có biên (`bool`) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-164-BB-01 | `is_generic`: P2 (`True`); `has_permission`: P1 (`True`) | `is_generic=True`, `has_permission -> True` | `view.dispatch(request, pk=1)` | Không gọi `get_object()`, gọi `super().dispatch(request, pk=1)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-164-BB-02 | `is_generic`: P1 (`False`); `has_permission`: P1 (`True`) | `is_generic=False`, `get_object -> obj`, `has_permission -> True` | `view.dispatch(request, pk=1)` | Gán `view.object = obj`, gọi `super().dispatch(request, pk=1)` và trả về kết quả | Đúng như kết quả mong đợi | Pass |
| V2-164-BB-03 | `is_generic`: P2 (`True`); `has_permission`: P2 (`False`) | `is_generic=True`, `has_permission -> False`, `permission_denied -> resp_403` | `view.dispatch(request)` | Không gọi `get_object()`, không gọi `super().dispatch`, trả về `resp_403` | Đúng như kết quả mong đợi | Pass |
| V2-164-BB-04 | `is_generic`: P1 (`False`); `has_permission`: P2 (`False`) | `is_generic=False`, `get_object -> obj`, `has_permission -> False` | `view.dispatch(request)` | Gán `view.object = obj`, không gọi `super().dispatch`, trả về `permission_denied()` | Đúng như kết quả mong đợi | Pass |
