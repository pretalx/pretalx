# V2-257 · `TemplateColumn.value` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 218–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_257_TemplateColumn_value.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.placeholder``, `Giá trị từ `super().value(**kwargs)``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.placeholder` | P1: chuỗi không rỗng (VD `"—"`); P2: `None` | không có | không có biên số – chỉ phân hoạch |
| Giá trị từ `super().value(**kwargs)` | P1: bằng `self.placeholder` (→ trả về `""`); P2: khác `self.placeholder` (→ trả về nguyên `result`) | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-257-BB-01 | placeholder: P1; super().value: P1 | stub `tables.TemplateColumn.value` trả về `"—"`; `self.placeholder = "—"` | `col.value(record=rec)` | Trả về `""` | Đúng như kết quả mong đợi | Pass |
| V2-257-BB-02 | placeholder: P1; super().value: P2 | stub `tables.TemplateColumn.value` trả về `"Hello"`; `self.placeholder = "—"` | `col.value(record=rec)` | Trả về `"Hello"` | Đúng như kết quả mong đợi | Pass |
| V2-257-BB-03 | placeholder: P2; super().value: P2 | stub `tables.TemplateColumn.value` trả về `"Hello"`; `self.placeholder = None` | `col.value(record=rec)` | Trả về `"Hello"` | Đúng như kết quả mong đợi | Pass |
| V2-257-BB-04 | placeholder: P2; super().value: P1 | stub `tables.TemplateColumn.value` trả về `None`; `self.placeholder = None` | `col.value(record=rec)` | Trả về `""` (do `None == None`) | Đúng như kết quả mong đợi | Pass |
