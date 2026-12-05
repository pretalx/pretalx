# V2-219 · `ReviewViewSet.get_unversioned_serializer_class` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/review.py` (dòng 96–99)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_219_ReviewViewSet_get_unversioned_serializer_class.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.method``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.method` | P1: thuộc `SAFE_METHODS` (`"GET"`, `"HEAD"`, `"OPTIONS"`) → `ReviewSerializer`; P2: không thuộc `SAFE_METHODS` (`"POST"`, `"PUT"`, `"PATCH"`, `"DELETE"`) → `ReviewWriteSerializer` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-219-BB-01 | self.request.method: P1 | `self.request.method = "GET"` | `ReviewViewSet.get_unversioned_serializer_class(view_stub)` | Trả về `ReviewSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-219-BB-02 | self.request.method: P1 | `self.request.method = "OPTIONS"` | `ReviewViewSet.get_unversioned_serializer_class(view_stub)` | Trả về `ReviewSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-219-BB-03 | self.request.method: P2 | `self.request.method = "POST"` | `ReviewViewSet.get_unversioned_serializer_class(view_stub)` | Trả về `ReviewWriteSerializer` | Đúng như kết quả mong đợi | Pass |
| V2-219-BB-04 | self.request.method: P2 | `self.request.method = "PATCH"` | `ReviewViewSet.get_unversioned_serializer_class(view_stub)` | Trả về `ReviewWriteSerializer` | Đúng như kết quả mong đợi | Pass |
