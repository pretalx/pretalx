# V2-259 · `JSONSerializer.render` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/export.py` (dòng 184–202)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_259_JSONSerializer_render.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``table` (`export_column_names()`, `as_values()`)`, ``file``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``table` (`export_column_names()`, `as_values()`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `table` (`export_column_names()`, `as_values()`) | P1: chỉ có dòng tiêu đề (0 dòng dữ liệu) → `"[]"`; P2: có 1 dòng dữ liệu khớp số cột → mảng JSON 1 phần tử; P3: có nhiều dòng dữ liệu (≥2) khớp số cột → mảng JSON ngăn cách `,\n` | P4: số phần tử trong dòng không khớp `len(names)` → `ValueError`; P5: `as_values()` rỗng hoàn toàn (không có dòng tiêu đề) → `StopIteration` | số dòng dữ liệu sau tiêu đề: 0 (biên dưới), 1 (cận biên dưới), 2 |
| `file` | P1: luồng binary hợp lệ (`io.BytesIO`) | không kiểm thử lỗi OS I/O | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-259-BB-01 | `table`: P1; `file`: P1 | `serializer = JSONSerializer()` | `names=["id", "name"]`, `rows=iter([["ID", "Name"]])`, `file=BytesIO()` | Nội dung ghi vào `file` là `"[]"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-02 | `table`: P2; `file`: P1 | `serializer = JSONSerializer()` | `names=["id", "name"]`, `rows=iter([["ID", "Name"], [1, "Alice"]])`, `file=BytesIO()` | JSON hợp lệ `[{"id": 1, "name": "Alice"}]`, kết thúc bằng `"\n]"` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-03 | `table`: P3; `file`: P1 | `serializer = JSONSerializer()` | `names=["id", "name"]`, `rows=iter([["ID", "Name"], [1, "A"], [2, "B"]])`, `file=BytesIO()` | JSON hợp lệ `[{"id": 1, "name": "A"}, {"id": 2, "name": "B"}]`, các phần tử ngăn cách bằng `,\n` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-04 | `table`: P4 | `serializer = JSONSerializer()` | `names=["id", "name"]`, `rows=iter([["ID", "Name"], [1]])`, `file=BytesIO()` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
| V2-259-BB-05 | `table`: P5 | `serializer = JSONSerializer()` | `names=["id"]`, `rows=iter([])`, `file=BytesIO()` | Ném `StopIteration` | Đúng như kết quả mong đợi | Pass |
