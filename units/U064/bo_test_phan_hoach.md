# U064 · `QuestionView.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 415–462)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U064_QuestionView_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| variant | P1: 'choices'/'multiple_choice' -> xử lý option; P2: khác ('text','number', None) | - | không có biên số – chỉ phân hoạch |
| options (file upload) | P1: có file; P2: không | - | không có biên số – chỉ phân hoạch |
| số option form đã thay đổi (loại trừ form mới có DELETE) | P1: 0; P2: >=1 | - | 0, 1 |
| formset.is_valid() | P1: True | P2: False | không có biên số – chỉ phân hoạch |
| Input [self, form] → created (_state.adding) | P1: tạo mới -> log '.create'; P2: cập nhật -> log '.update' với old/new | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U064-BB-01 | variant: P2; created (_state.adding): P1 | orga; event demo | POST tạo câu hỏi variant='text' | Câu hỏi lưu với event=demo; không động tới formset; log action '.create' (orga=True); trả về response của super().form_valid | Đúng như kết quả mong đợi | Pass |
| U064-BB-02 | variant: P1; options (file upload): P2; formset.is_valid(): P1; created (_state.adding): P2 | câu hỏi q đã tồn tại question='Old', variant 'choices' | POST cập nhật question='New', variant 'choices', không file; formset 2 option hợp lệ | Câu hỏi lưu; save_related_formset(formset, parent=question, fk_field='question') tạo 2 AnswerOption; log '.update' với old_data chứa 'Old' và new_data chứa 'New' | Đúng như kết quả mong đợi | Pass |
| U064-BB-03 | options (file upload): P1; số option form đã thay đổi (loại trừ form mới có DELETE): P1 | variant 'multiple_choice'; formset không có form nào thay đổi | POST tạo câu hỏi kèm file options | Không lỗi; câu hỏi lưu; save_related_formset không được gọi (save_options False); log '.create' | Đúng như kết quả mong đợi | Pass |
| U064-BB-04 | số option form đã thay đổi (loại trừ form mới có DELETE): P2 | variant 'choices'; option hiện có pk=4 đánh DELETE và 1 option mới đã điền | POST kèm file options | messages.error 'You cannot change the options and upload an option file at the same time.'; form_invalid (200); không lưu | Đúng như kết quả mong đợi | Pass |
| U064-BB-05 | formset.is_valid(): P2 | variant 'choices', không file; formset có option rỗng bắt buộc | POST | form_invalid; câu hỏi không được lưu; không log | Đúng như kết quả mong đợi | Pass |
