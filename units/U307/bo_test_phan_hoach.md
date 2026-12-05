# U307 · `_build_boolean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/forms/question.py` (dòng 70–78)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U307_build_boolean.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| question.required | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| initial | P1: 'True'; P2: chuỗi khác ('False', 'true'); P3: falsy (None/'') | - | không có biên số – chỉ phân hoạch |
| question.default_answer (khi initial falsy) | P1: truthy; P2: falsy | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U307-BB-01 | question.required: P1; initial: P1 | question required=True | initial='True', help_text='h' | BooleanField; widget.attrs={'required':'required'}; help_text='h'; field.initial=True | Đúng như kết quả mong đợi | Pass |
| U307-BB-02 | question.required: P2; initial: P2 | question required=False | initial='true' | widget.attrs={}; field.initial=False (so sánh phân biệt hoa thường) | Đúng như kết quả mong đợi | Pass |
| U307-BB-03 | initial: P3; default_answer: P1 | required=False; default_answer='True' | initial='' | field.initial=True | Đúng như kết quả mong đợi | Pass |
| U307-BB-04 | initial: P3; default_answer: P2 | required=False; default_answer=None | initial=None | field.initial=False | Đúng như kết quả mong đợi | Pass |
