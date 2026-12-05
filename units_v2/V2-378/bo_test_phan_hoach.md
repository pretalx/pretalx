# V2-378 · `annotate_requires_signup` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 218–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_378_annotate_requires_signup.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``target``, ``queryset.query.annotations``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``target``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `queryset.query.annotations` | P1: đã chứa `"_annotated_requires_signup"`; P2: chưa chứa `"_annotated_requires_signup"` | | không có biên số – chỉ phân hoạch |
| `target` | P1: `None` hoặc `""` (không tiền tố); P2: chuỗi không rỗng (vd. `"submission"`) | | độ dài chuỗi `target`: 0 (`""`, biên dưới), 1 (`"s"`, cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-378-BB-01 | `annotations`: P1; `target`: P1 | `queryset.query.annotations = {"_annotated_requires_signup": ...}` | `annotate_requires_signup(queryset, target=None)` | Trả về nguyên `queryset`, không gọi `queryset.annotate` | Đúng như kết quả mong đợi | Pass |
| V2-378-BB-02 | `annotations`: P2; `target`: P1 | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target=None)` | Gọi `queryset.annotate(_annotated_requires_signup=Case(...))` không tiền tố và trả về kết quả `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-378-BB-03 | `annotations`: P2; `target`: P2 | `queryset.query.annotations = {}` | `annotate_requires_signup(queryset, target="submission")` | Gọi `queryset.annotate(_annotated_requires_signup=Case(...))` với tiền tố `"submission__"` cho cả 4 `When` và trả về kết quả `annotate` | Đúng như kết quả mong đợi | Pass |
