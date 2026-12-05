# V2-273 · `CRUDView.form_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 391–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_273_CRUDView_form_handler.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.object | P1: đối tượng hiện có (chế độ cập nhật); P2: `None` (chế độ tạo mới) | không có | không có biên số – chỉ phân hoạch |
| request (POST, FILES) | P1: request mang dữ liệu POST/FILES hợp lệ khiến `form.is_valid()` trả về `True` | P2: request mang dữ liệu khiến `form.is_valid()` trả về `False` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-273-BB-01 | self.object: P2 (`None`); request: P1 (form hợp lệ) | Stub `transaction.Atomic`, `self.get_form` trả về form có `is_valid() == True` | `CRUDView.form_handler(self_gia, request)` | Gọi `self.get_form(instance=None, data=request.POST, files=request.FILES)` và trả về `self.form_valid(form)` | Đúng như kết quả mong đợi | Pass |
| V2-273-BB-02 | self.object: P1 (object); request: P2 (form không hợp lệ) | Stub `transaction.Atomic`, `self.get_form` trả về form có `is_valid() == False` | `CRUDView.form_handler(self_gia, request)` | Gọi `self.get_form(instance=obj, data=request.POST, files=request.FILES)` và trả về `self.form_invalid(form)` | Đúng như kết quả mong đợi | Pass |
