# V2-348 · `ReviewAssignment.form_invalid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 924–936)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_348_ReviewAssignment_form_invalid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `is_htmx(self.request)` | P1: `True` (request HTMX) → render partial template; P2: `False` (request thường) → gọi `super().form_invalid(form)` | Không có | không có biên số – chỉ phân hoạch |
| `self.request.POST.get("_field", "")` | P1: mã trường tồn tại trong `form` → truyền `form[field_code]` vào context | P2: mã trường không tồn tại trong `form` (hoặc thiếu `_field` → `""` không có trong `form`) → `KeyError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-348-BB-01 | `is_htmx`: P1 (`True`); `_field`: P1 | `form = {"reviewer_1": bound_field}`, `self.form_type = "reviewer"` | HTMX request với `POST={"_field": "reviewer_1"}` | Gọi `render(request, "orga/review/assignment.html#assignment-field", {"form_field": bound_field, "field_code": "reviewer_1", "direction": "reviewer"})` và trả về response | Đúng như kết quả mong đợi | Pass |
| V2-348-BB-02 | `is_htmx`: P1 (`True`); `_field`: P2 (không tồn tại) | `form = {"reviewer_1": bound_field}` | HTMX request với `POST={"_field": "missing"}` | Ném `KeyError` | Đúng như kết quả mong đợi | Pass |
| V2-348-BB-03 | `is_htmx`: P2 (`False`) | `super().form_invalid` trả về `super_resp` | Request thường (không có header HTMX), `form` bất kỳ | Gọi `super().form_invalid(form)` và trả về `super_resp`; không gọi `render` | Đúng như kết quả mong đợi | Pass |
