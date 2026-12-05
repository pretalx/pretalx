# U090 · `PretalxTable.order_by` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 306–335)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U090_PretalxTable_order_by.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| _ordering_applied | P1: False (dùng setter cha); P2: True | - | không có biên số – chỉ phân hoạch |
| value | P1: chuỗi 'a,-b'; P2: tuple/list; P3: None/rỗng | - | không có biên số – chỉ phân hoạch |
| từng alias | P1: cột tồn tại & orderable | P2: không tồn tại; P3: không orderable | không có biên số – chỉ phân hoạch |
| số alias hợp lệ & len(_order_by) cũ | P1: 1 hợp lệ và cũ >=2 (giữ cấp dưới); P2: 1 hợp lệ và cũ <2; P3: >=2 hợp lệ | - | len cũ: 1, 2; tổng sau gộp: 5, 6 (cắt còn 5) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U090-BB-01 | _ordering_applied: P1 | _ordering_applied=False | order_by='title' | gọi setter của django_tables2 (dữ liệu được sắp lại theo title) | Đúng như kết quả mong đợi | Pass |
| U090-BB-02 | _ordering_applied: P2; value: P1; từng alias: P1; số alias hợp lệ & len(_order_by) cũ: P3 | _ordering_applied=True; _order_by cũ=('a','b','c'); cột title, state orderable | order_by='title,-state' | _order_by == ('title','-state') (>=2 alias hợp lệ nên không giữ cấp cũ); không sắp lại dữ liệu | Đúng như kết quả mong đợi | Pass |
| U090-BB-03 | _ordering_applied: P2; value: P2; số alias hợp lệ & len(_order_by) cũ: P1 | _ordering_applied=True; _order_by cũ=('state','-track'); cột title orderable | order_by=['-title'] (list) | _order_by == ('-title','-track') | Đúng như kết quả mong đợi | Pass |
| U090-BB-04 | value: P3 | applied True | order_by=None | _order_by == () rỗng | Đúng như kết quả mong đợi | Pass |
| U090-BB-05 | từng alias: P2 | _ordering_applied=True; cột title orderable | order_by=['x','title'] | _order_by == ('title',) ('x' không tồn tại bị loại) | Đúng như kết quả mong đợi | Pass |
| U090-BB-06 | từng alias: P3 | _ordering_applied=True; 'actions' không orderable | order_by=['actions','title'] | _order_by == ('title',) | Đúng như kết quả mong đợi | Pass |
