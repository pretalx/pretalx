# U119 · `form_errors` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/templatetags/form_errors.py` (dòng 28–52)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U119_form_errors.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| forms (sau _flatten) | P1: rỗng; P2: Form; P3: FormSet (có non_form_errors) + các form con; P4: None (bị bỏ) | - | số form: 0, 1, 2 |
| form.error_summary_rendered | P1: chưa có/False → xử lý và đánh dấu True | P2: True → bỏ qua (tránh lặp) | không có biên số – chỉ phân hoạch |
| fields | P1: True → field_errors; P2: False → [] | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U119-BB-01 | forms (sau _flatten): P3; form.error_summary_rendered: P1; fields: P2 | FormSet non_form_errors=['Too many'], form con 1 có non_field_error 'X' và field lỗi | form_errors(formset, fields=False) | errors==['Too many','X']; field_errors==[]; formset và form con đều được đánh dấu rendered | Đúng như kết quả mong đợi | Pass |
| U119-BB-02 | forms (sau _flatten): P4 | - | form_errors(None) | Trả về {'errors': [], 'field_errors': []} (None bị bỏ) | Đúng như kết quả mong đợi | Pass |
| U119-BB-03 | form.error_summary_rendered: P2 | form đã được form_errors xử lý 1 lần (error_summary_rendered=True) | form_errors(form) lần 2 | Trả về {'errors': [], 'field_errors': []} | Đúng như kết quả mong đợi | Pass |
