# U124 · `QuestionOrgaForm._get_pending_option_count` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 484–496)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U124_QuestionOrgaForm__get_pending_option_count.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance.pk | P1: có (đếm options hiện tại); P2: None (current=0) | - | current: 0, 1, nhiều |
| cleaned_data['options'] (uploaded) | P1: list không rỗng; P2: None/[] | - | len: 0, 1, nhiều |
| options_replace | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| option_formset | P1: None; P2: không hợp lệ; P3: hợp lệ | - | không có biên số – chỉ phân hoạch |
| từng form trong formset | P1: có answer, không DELETE (đếm); P2: answer rỗng; P3: DELETE=True | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U124-BB-01 | instance.pk: P1; uploaded: P1; options_replace: P1 | instance có 3 options | options=['a','b'], options_replace=True | Trả về 2 | Đúng như kết quả mong đợi | Pass |
| U124-BB-02 | instance.pk: P2; uploaded: P1; options_replace: P2 | instance chưa lưu | options=['a'], replace=False | Trả về 1 | Đúng như kết quả mong đợi | Pass |
| U124-BB-03 | instance.pk: P1; uploaded: P2; option_formset: P1 | instance có 3 options; option_formset=None | options=None | Trả về 3 (current) | Đúng như kết quả mong đợi | Pass |
| U124-BB-04 | instance.pk: P1; uploaded: P2; option_formset: P2 | instance 2 options; formset không hợp lệ | options=None | Trả về 2 | Đúng như kết quả mong đợi | Pass |
| U124-BB-05 | uploaded: P2; option_formset: P3; từng form: P1 | formset hợp lệ: [{'answer':'A'},{'answer':'C'}] | options=None | Trả về 2 | Đúng như kết quả mong đợi | Pass |
| U124-BB-06 | uploaded: P2; option_formset: P3; từng form: P2 | formset hợp lệ: [{'answer':'A'},{'answer':''}] | options=None | Trả về 1 (form answer rỗng không đếm) | Đúng như kết quả mong đợi | Pass |
| U124-BB-07 | uploaded: P2; option_formset: P3; từng form: P3 | formset hợp lệ: [{'answer':'A'},{'answer':'B','DELETE':True}] | options=None | Trả về 1 (form DELETE không đếm) | Đúng như kết quả mong đợi | Pass |
