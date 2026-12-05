# U289 · `QuestionView.get_generic_title` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 279–287)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U289_QuestionView_get_generic_title.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| instance | P1: có instance -> 'Custom field “<question>”'; P2: None | - | không có biên số – chỉ phân hoạch |
| self.action | P1: 'create' -> 'New custom field'; P2: khác -> 'Custom fields' | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U289-BB-01 | instance: P1; self.action: P1 | Question question='Shirt size'; view.action='create' | get_generic_title(instance=q) | 'Custom field' + ' ' + quotation_open + 'Shirt size' + quotation_close (vd 'Custom field “Shirt size”'); instance được ưu tiên trước action | Đúng như kết quả mong đợi | Pass |
| U289-BB-02 | instance: P2; self.action: P2 | view.action='list' | get_generic_title() | 'Custom fields' | Đúng như kết quả mong đợi | Pass |
| U289-BB-03 | instance: P2; self.action: P1 | view.action='create' | get_generic_title() | 'New custom field' | Đúng như kết quả mong đợi | Pass |
