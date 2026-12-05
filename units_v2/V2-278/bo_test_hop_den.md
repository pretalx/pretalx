# Bộ kiểm thử Hộp đen hợp nhất — V2-278 (`OrgaTableMixin.get_context_data`)

- **File nguồn:** `src/pretalx/common/views/generic.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_278_OrgaTableMixin_get_context_data.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `context["table"] (từ super)`, `**kwargs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `context["table"] (từ super)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có table với table.page khác None (has_other_pages() == True hoặc False); P2: không có key "table" hoặc table=None; P3: table không có thuộc tính page; P4: table.page is None | không có | không có biên số – chỉ phân hoạch |
| `**kwargs` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có hoặc không có tham số từ khóa chuyển xuống super().get_context_data(**kwargs) | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-278-BB-01` | Phân hoạch | table: P1 (has_other_pages()=True); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": table, "extra": 1} với table.page khác None | mixin.get_context_data(extra=1) | context["page_obj"] is table.page, context["paginator"] is table.paginator, context["is_paginated"] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-02` | Phân hoạch | table: P2 (không có "table"); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {} | mixin.get_context_data() | Trả về {} (không có page_obj, paginator, is_paginated) | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-03` | Phân hoạch | table: P3 (table không có page); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": SimpleNamespace()} | mixin.get_context_data() | Trả về {"table": table} không có page_obj, paginator, is_paginated | Đúng như kết quả mong đợi | **Pass** |
| `V2-278-BB-04` | Phân hoạch | table: P4 (table.page is None); kwargs: P1 | Stub SingleTableMixin.get_context_data trả về {"table": SimpleNamespace(page=None)} | mixin.get_context_data() | Trả về {"table": table} không có page_obj, paginator, is_paginated | Đúng như kết quả mong đợi | **Pass** |
