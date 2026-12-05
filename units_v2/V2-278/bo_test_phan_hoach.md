# V2-278 · `OrgaTableMixin.get_context_data` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 744–754)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_278_OrgaTableMixin_get_context_data.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `context["table"] (từ super)`, `**kwargs`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| context["table"] (từ super) | P1: có `table` với `table.page` khác `None` (`has_other_pages() == True` hoặc `False`); P2: không có key `"table"` hoặc `table=None`; P3: `table` không có thuộc tính `page`; P4: `table.page is None` | không có | không có biên số – chỉ phân hoạch |
| **kwargs | P1: có hoặc không có tham số từ khóa chuyển xuống `super().get_context_data(**kwargs)` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-278-BB-01 | table: P1 (`has_other_pages()=True`); kwargs: P1 | Stub `SingleTableMixin.get_context_data` trả về `{"table": table, "extra": 1}` với `table.page` khác `None` | `mixin.get_context_data(extra=1)` | `context["page_obj"] is table.page`, `context["paginator"] is table.paginator`, `context["is_paginated"] is True` | Đúng như kết quả mong đợi | Pass |
| V2-278-BB-02 | table: P2 (không có `"table"`); kwargs: P1 | Stub `SingleTableMixin.get_context_data` trả về `{}` | `mixin.get_context_data()` | Trả về `{}` (không có `page_obj`, `paginator`, `is_paginated`) | Đúng như kết quả mong đợi | Pass |
| V2-278-BB-03 | table: P3 (`table` không có `page`); kwargs: P1 | Stub `SingleTableMixin.get_context_data` trả về `{"table": SimpleNamespace()}` | `mixin.get_context_data()` | Trả về `{"table": table}` không có `page_obj`, `paginator`, `is_paginated` | Đúng như kết quả mong đợi | Pass |
| V2-278-BB-04 | table: P4 (`table.page is None`); kwargs: P1 | Stub `SingleTableMixin.get_context_data` trả về `{"table": SimpleNamespace(page=None)}` | `mixin.get_context_data()` | Trả về `{"table": table}` không có `page_obj`, `paginator`, `is_paginated` | Đúng như kết quả mong đợi | Pass |
