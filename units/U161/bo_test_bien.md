# U161 · `OrgaTableMixin.get_paginate_by` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/generic.py` (dòng 672–686)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U161_OrgaTableMixin_get_paginate_by.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U161-BB-07 | Biên | GET page_size: 1 (min) | table_class=None | GET ?page_size=1 | Trả 1 | Đúng như kết quả mong đợi | Pass |
| U161-BB-08 | Biên | GET page_size: 250 (max) | table_class=None | GET ?page_size=250 | Trả 250 | Đúng như kết quả mong đợi | Pass |
| U161-BB-09 | Biên | _table_page_size: 0 | _table_page_size=0, paginate_by=None, table_class=SubmissionTable | GET không page_size | Trả 50 | Đúng như kết quả mong đợi | Pass |
| U161-BB-10 | Cận biên | GET page_size: 0 (min-1) | table_class=None, paginate_by=None | GET ?page_size=0 | Trả 50 (bỏ qua page_size) | Đúng như kết quả mong đợi | Pass |
| U161-BB-11 | Cận biên | GET page_size: 2 (min+1) | table_class=None | GET ?page_size=2 | Trả 2 | Đúng như kết quả mong đợi | Pass |
| U161-BB-12 | Cận biên | GET page_size: 249 (max-1) | table_class=None | GET ?page_size=249 | Trả 249 | Đúng như kết quả mong đợi | Pass |
| U161-BB-13 | Cận biên | GET page_size: 251 (max+1) | table_class=None | GET ?page_size=251 | Trả 250 (kẹp) | Đúng như kết quả mong đợi | Pass |
| U161-BB-14 | Cận biên | _table_page_size: 251 | _table_page_size=251 | GET không page_size | Trả 250 | Đúng như kết quả mong đợi | Pass |
