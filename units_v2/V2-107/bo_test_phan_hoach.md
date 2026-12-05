# V2-107 · `copy_table_exports` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/receivers.py` (dòng 111–148)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_107_copy_table_exports.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `Danh sách `TableExport` của `source``, ``other` (slug sự kiện nguồn)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`Danh sách `TableExport` của `source``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `other` (slug sự kiện nguồn) | P1: không khớp `Event` nào (`source is None`); P2: khớp 1 `Event` (không phân biệt hoa thường) | — | không có biên |
| Danh sách `TableExport` của `source` | P1: rỗng `[]`; P2: có bản ghi với `columns`/`ordering`/`filters` đầy đủ; P3: có bản ghi với `columns`/`ordering`/`filters` là `None` | — | số `TableExport`: 0 (biên), 1, 2 (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-107-BB-01 | `other`: P1 (`source is None`) | `Event.objects.filter(...).first()` trả về `None` | `copy_table_exports(sender=target, other="missing", ...)` | Trả về `None`; không truy vấn `TableExport`, không gọi `_option_map` | Đúng như kết quả mong đợi | Pass |
| V2-107-BB-02 | `other`: P2; `exports`: P1 (`[]`) | `source` tồn tại; `TableExport.objects.filter(event=source)` trả về `[]` | `copy_table_exports(sender=target, other="SRC", ...)` | Trả về `None`; không gọi `_option_map` và không lưu bản ghi nào | Đúng như kết quả mong đợi | Pass |
| V2-107-BB-03 | `other`: P2; `exports`: P2 (dữ liệu đầy đủ) | 1 `TableExport` với `pk=5`, `columns=["q_1"]`, `ordering=["-q_1"]`, `filters={"track": [1]}` | `copy_table_exports(sender=target, other="src", ...)` | `export.pk is None`, `export.event is target`, `columns`/`ordering`/`filters` được remap đúng và gọi `export.save()` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-107-BB-04 | `other`: P2; `exports`: P3 (`columns=None`, `ordering=None`, `filters=None`) | 1 `TableExport` có `columns=None`, `ordering=None`, `filters=None` | `copy_table_exports(sender=target, other="src", ...)` | Truyền `[]` cho `remap_columns` và `{}` cho `remap_filters`; `export.save()` được gọi 1 lần | Đúng như kết quả mong đợi | Pass |
