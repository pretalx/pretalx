# U161 · `OrgaTableMixin.get_paginate_by` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 672–686)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U161_OrgaTableMixin_get_paginate_by.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| table_class & _table_page_size | P1: table_class có & chưa có _table_page_size -> None; P2: table_class None hoặc đã có _table_page_size | - | không có biên số – chỉ phân hoạch |
| GET page_size | P1: số nguyên trong [1, max_page_size]; P2: > max -> kẹp về max | P3: <1 (0, âm); P4: không phải số / vắng | 0, 1, 2, 50, 249, 250, 251 (max=MAX_PAGINATION_LIMIT=250) |
| _table_page_size (đã lưu) | P1: số dương (kẹp về max); P2: 0/None -> bỏ qua | - | 0, 1, 250, 251 |
| paginate_by | P1: có; P2: None -> DEFAULT_PAGINATION=50 | - | không có biên số – chỉ phân hoạch |
| max_page_size | P1: mặc định settings (250); P2: thuộc tính riêng; P3: None (không kẹp) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U161-BB-01 | table_class & _table_page_size: P1 | table_class=SubmissionTable, chưa có _table_page_size | get_paginate_by() | Trả None | Đúng như kết quả mong đợi | Pass |
| U161-BB-02 | table_class & _table_page_size: P2; GET page_size: P1; _table_page_size (đã lưu): P1; paginate_by: P1; max_page_size: P1 | table_class=None; _table_page_size=100; paginate_by=20; max_page_size mặc định (250) | GET ?page_size=30 | Trả 30 (page_size của request ưu tiên hơn giá trị đã lưu và paginate_by) | Đúng như kết quả mong đợi | Pass |
| U161-BB-03 | table_class & _table_page_size: P2; GET page_size: P2; _table_page_size (đã lưu): P2; paginate_by: P2; max_page_size: P2 | table_class=None; _table_page_size=None; paginate_by=None; view.max_page_size=100 | GET ?page_size=1000 | Trả 100 (kẹp về max_page_size của view) | Đúng như kết quả mong đợi | Pass |
| U161-BB-04 | table_class & _table_page_size: P2; GET page_size: P1; max_page_size: P3 | table_class=None; view.max_page_size=None | GET ?page_size=1000 | Trả 1000 (không kẹp) | Đúng như kết quả mong đợi | Pass |
| U161-BB-05 | table_class & _table_page_size: P2; GET page_size: P3; _table_page_size (đã lưu): P1; max_page_size: P1 | table_class=None; _table_page_size=100 | GET ?page_size=-5 | Bỏ qua page_size; trả 100 (giá trị đã lưu) | Đúng như kết quả mong đợi | Pass |
| U161-BB-06 | table_class & _table_page_size: P2; GET page_size: P4; _table_page_size (đã lưu): P2; paginate_by: P1 | table_class=None; _table_page_size=None; paginate_by=20 | GET ?page_size=abc | Bỏ qua page_size; trả 20 | Đúng như kết quả mong đợi | Pass |
