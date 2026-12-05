# U152 · `FunctionOrderMixin.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 62–85)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U152_FunctionOrderMixin___init.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| order_by | P1: None/[]/'' (falsy); P2: dict {field: expression}; P3: chuỗi đơn; P4: list/tuple chuỗi; P5: list có expression (Lower(F)) | P6: expression mà source_expressions[0] không có .name (Value, F trần) | số phần tử list: 0, 1, 2 |
| độ lồng Transform trong expression | P1: 0 lớp (Lower('x')); P2: >=1 lớp lồng (Lower(Upper('x'))) | - | 0, 1, 2 lớp |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U152-BB-01 | order_by: P1 | SortableColumn | order_by=None | order_function_lookup={}; column.order_by rỗng/mặc định (super nhận None) | Đúng như kết quả mong đợi | Pass |
| U152-BB-02 | order_by: P2 | - | order_by={'title': Lower('title')} | order_function_lookup={'title': Lower('title')}; order_by=('title',) | Đúng như kết quả mong đợi | Pass |
| U152-BB-03 | order_by: P3 | - | order_by='name' | order_function_lookup={}; order_by=('name',) | Đúng như kết quả mong đợi | Pass |
| U152-BB-04 | order_by: P4 | SortableColumn | order_by=('name','title') | order_function_lookup={}; order_by=('name','title') | Đúng như kết quả mong đợi | Pass |
| U152-BB-05 | order_by: P5; độ lồng Transform trong expression: P1 | - | order_by=['name', Lower('title')] | order_function_lookup={'title': Lower('title')}; order_by=('name','title') | Đúng như kết quả mong đợi | Pass |
| U152-BB-06 | order_by: P5; độ lồng Transform trong expression: P2 | - | order_by=[Lower(Upper('title'))] | lookup={'title': <expr gốc>}; order_by=('title',) | Đúng như kết quả mong đợi | Pass |
| U152-BB-07 | order_by: P6 | - | order_by=[F('title')] | kỳ vọng lookup theo 'title' hoặc lỗi cấu hình rõ ràng; thực tế AttributeError (F không có source_expressions) [NGHI LỖI] | XFAIL (NGHI LỖI: F('title') gây AttributeError (không có source_expressions)) | XFAIL |
