# V2-379 · `annotate_assigned_reviews` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 324–328)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_379_annotate_assigned_reviews.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``queryset.query.annotations``, ``event``, ``user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `queryset.query.annotations` | P1: đã chứa khóa `"is_assigned"`; P2: chưa chứa khóa `"is_assigned"` | | không có biên số – chỉ phân hoạch |
| `event` | P1: đối tượng sự kiện hợp lệ | | không có biên số – chỉ phân hoạch |
| `user` | P1: người dùng có `assigned_reviews.filter(...)` hợp lệ | | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-379-BB-01 | `annotations`: P1; `event`: P1; `user`: P1 | `queryset.query.annotations = {"is_assigned": ...}` | `annotate_assigned_reviews(queryset, event, user)` | Trả về nguyên `queryset`, không gọi `user.assigned_reviews.filter` và `queryset.annotate` | Đúng như kết quả mong đợi | Pass |
| V2-379-BB-02 | `annotations`: P2; `event`: P1; `user`: P1 | `queryset.query.annotations = {}` | `annotate_assigned_reviews(queryset, event, user)` | Gọi `user.assigned_reviews.filter(event=event, pk=OuterRef("pk"))`, gọi `queryset.annotate(is_assigned=Exists(Subquery(assigned)))` và trả về kết quả `annotate` | Đúng như kết quả mong đợi | Pass |
