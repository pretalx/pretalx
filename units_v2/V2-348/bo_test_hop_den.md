# Bộ kiểm thử Hộp đen hợp nhất — V2-348 (`ReviewAssignment.form_invalid`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_348_ReviewAssignment_form_invalid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `is_htmx(self.request)`, `self.request.POST.get("_field", "")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `is_htmx(self.request)` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: True (request HTMX) → render partial template; P2: False (request thường) → gọi super().form_invalid(form) | Không có | không có biên số – chỉ phân hoạch |
| `self.request.POST.get("_field", "")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: mã trường tồn tại trong form → truyền form[field_code] vào context | P2: mã trường không tồn tại trong form (hoặc thiếu _field → "" không có trong form) → KeyError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-348-BB-01` | Phân hoạch | is_htmx: P1 (True); _field: P1 | form = {"reviewer_1": bound_field}, self.form_type = "reviewer" | HTMX request với POST={"_field": "reviewer_1"} | Gọi render(request, "orga/review/assignment.html#assignment-field", {"form_field": bound_field, "field_code": "reviewer_1", "direction": "reviewer"}) và trả về response | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-02` | Phân hoạch | is_htmx: P1 (True); _field: P2 (không tồn tại) | form = {"reviewer_1": bound_field} | HTMX request với POST={"_field": "missing"} | Ném KeyError | Đúng như kết quả mong đợi | **Pass** |
| `V2-348-BB-03` | Phân hoạch | is_htmx: P2 (False) | super().form_invalid trả về super_resp | Request thường (không có header HTMX), form bất kỳ | Gọi super().form_invalid(form) và trả về super_resp; không gọi render | Đúng như kết quả mong đợi | **Pass** |
