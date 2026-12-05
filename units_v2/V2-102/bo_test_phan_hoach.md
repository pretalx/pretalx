# V2-102 · `FormFlowStep.get_form` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/cfp/flow/base.py` (dòng 157–178)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_102_FormFlowStep_get_form.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.get_files()` (`stored_files`)`, ``from_storage``, ``self.request.method``, ``self.get_form_data()``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.get_files()` (`stored_files`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `from_storage` | P1: `False`; P2: `True` | — | không có biên (bool) |
| `self.request.method` | P1: `"GET"`; P2: `"POST"` (khác `"GET"`) | — | không có biên |
| `self.get_form_data()` | P1: `None` / `{}` (rỗng); P2: dict có dữ liệu | — | không có biên |
| `self.get_files()` (`stored_files`) | P1: `None` / `{}` (rỗng); P2: có phần tử chưa tồn tại trong `FILES` và chưa bị clear; P3: có phần tử trùng khóa trong `FILES`; P4: có phần tử bị `_is_cleared(key)=True` | — | số phần tử `stored_files` trong nhánh POST: 0 (biên), 1, 2 (cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-102-BB-01 | `method`: P1 (`GET`); `from_storage`: P1 (`False`); `get_form_data`: P1 (`{}`) | `initial={'title': 'Init'}`, `stored_files={'f1': file1}` | `get_form(from_storage=False)` | `form_class` nhận `data=None, initial={'title': 'Init'}, files=None`; gọi `_annotate_stored_filenames(form, stored_files)`; trả về `form` | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-02 | `method`: P1 (`GET`); `from_storage`: P1 (`False`); `get_form_data`: P2 (`{'title': 'Saved'}`) | `stored_files={'f1': file1}` | `get_form(from_storage=False)` | `form_class` nhận `data={'title': 'Saved'}, initial={}, files={'f1': file1}`; gọi `_annotate_stored_filenames` | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-03 | `method`: P2 (`POST`); `from_storage`: P2 (`True`); `get_form_data`: P2 | `request.method='POST'`, `data={'title': 'Stored'}`, `stored_files={'f1': file1}` | `get_form(from_storage=True)` | Đi nhánh storage: `form_class` nhận `data={'title': 'Stored'}, initial={}, files={'f1': file1}` | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-04 | `method`: P2 (`POST`); `from_storage`: P1 (`False`); `stored_files`: P2 | `request.FILES={}`, `stored_files={'f1': file1}`, `_is_cleared('f1')=False` | `get_form(from_storage=False)` | `form_class` nhận `data=request.POST`, `files={'f1': file1}`; `request.FILES` gốc không bị thay đổi | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-05 | `method`: P2 (`POST`); `from_storage`: P1 (`False`); `stored_files`: P3 (trùng khóa `FILES`) | `request.FILES={'f1': new_file}`, `stored_files={'f1': old_file}`, `_is_cleared=False` | `get_form(from_storage=False)` | Giữ nguyên `files['f1'] == new_file`, không ghi đè bởi `old_file` | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-06 | `method`: P2 (`POST`); `from_storage`: P1 (`False`); `stored_files`: P4 (`_is_cleared=True`) | `request.FILES={}`, `stored_files={'f1': old_file}`, `_is_cleared('f1')=True` | `get_form(from_storage=False)` | Không gộp `'f1'` vào `files` (`files == {}`) | Đúng như kết quả mong đợi | Pass |
| V2-102-BB-07 | `method`: P2 (`POST`); `from_storage`: P1 (`False`); `stored_files`: P1 (`None`) | `request.FILES={'f2': f2}`, `stored_files=None` | `get_form(from_storage=False)` | Không lỗi; `form_class` nhận `files={'f2': f2}` | Đúng như kết quả mong đợi | Pass |
