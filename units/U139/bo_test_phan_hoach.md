# U139 · `CRUDView.get_url_pattern` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/generic.py` (dòng 629–640)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U139_CRUDView_get_url_pattern.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| action | P1: list; P2: create; P3: detail; P4: update; P5: delete | P6: action khác (vd 'export') | không có biên số – chỉ phân hoạch |
| cls.detail_is_update | P1: True; P2: False | - | không có biên số – chỉ phân hoạch |
| path_converter / lookup_field | P1: mặc định int/pk; P2: tuỳ biến (str/code) | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U139-BB-01 | action: P1; cls.detail_is_update: P2; path_converter / lookup_field: P1 | detail_is_update=False; path_converter='int', lookup_field='pk' | get_url_pattern('speakers', 'list') | Trả 'speakers/' | Đúng như kết quả mong đợi | Pass |
| U139-BB-02 | action: P2; cls.detail_is_update: P2; path_converter / lookup_field: P1 | detail_is_update=False; mặc định int/pk | get_url_pattern('speakers','create') | Trả 'speakers/new/' | Đúng như kết quả mong đợi | Pass |
| U139-BB-03 | action: P3; cls.detail_is_update: P1; path_converter / lookup_field: P1 | detail_is_update=True; mặc định int/pk | get_url_pattern('speakers','detail') | Trả 'speakers/<int:pk>/' | Đúng như kết quả mong đợi | Pass |
| U139-BB-04 | action: P4; cls.detail_is_update: P2; path_converter / lookup_field: P2 | detail_is_update=False; path_converter='str', lookup_field='code' | get_url_pattern('talks','update') | Trả 'talks/<str:code>/edit/' | Đúng như kết quả mong đợi | Pass |
| U139-BB-05 | action: P5; cls.detail_is_update: P1; path_converter / lookup_field: P1 | detail_is_update=True; mặc định int/pk | get_url_pattern('speakers','delete') | Trả 'speakers/<int:pk>/delete/' | Đúng như kết quả mong đợi | Pass |
| U139-BB-06 | action: P6; cls.detail_is_update: P2; path_converter / lookup_field: P1 | detail_is_update=False; mặc định int/pk | get_url_pattern('speakers','export') | Trả None [NGHI LỖI: action không hỗ trợ trả None thay vì báo lỗi, path(None,...) sẽ hỏng về sau] | Đúng như kết quả mong đợi | Pass |
