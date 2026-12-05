# V2-283 · `OrderActionMixin.order_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 483–487)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_283_OrderActionMixin_order_handler.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``request.POST["order"]``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `request.POST["order"]` | P1: chuỗi không rỗng chứa danh sách ID phân cách bởi `,` → gọi `reorder_queryset` rồi gọi `self.list`; P2: chuỗi rỗng `""` hoặc thiếu khóa `"order"` → bỏ qua `reorder_queryset`, chỉ gọi `self.list` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-283-BB-01 | `request.POST["order"]`: P1 | `self.get_queryset()` trả về `qs`, `self.list` trả về `resp`, stub `reorder_queryset` | `request.POST = {"order": "3,1,2"}`, `args=("a",)`, `kwargs={"k": 1}` | Gọi `reorder_queryset(qs, ["3", "1", "2"])` và trả về `resp` từ `self.list(request, "a", k=1)` | Đúng như kết quả mong đợi | Pass |
| V2-283-BB-02 | `request.POST["order"]`: P2 (thiếu khóa) | `self.get_queryset()` trả về `qs`, `self.list` trả về `resp`, stub `reorder_queryset` | `request.POST = {}` | Không gọi `reorder_queryset`, trả về `resp` từ `self.list(request)` | Đúng như kết quả mong đợi | Pass |
| V2-283-BB-03 | `request.POST["order"]`: P2 (chuỗi rỗng) | `self.get_queryset()` trả về `qs`, `self.list` trả về `resp`, stub `reorder_queryset` | `request.POST = {"order": ""}` | Không gọi `reorder_queryset`, trả về `resp` từ `self.list(request)` | Đúng như kết quả mong đợi | Pass |
