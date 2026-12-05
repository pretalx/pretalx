# U208 · `PretalxTable._reflect_data_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/table.py` (dòng 277–288)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U208_PretalxTable__reflect_data_ordering.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| data.data.query.order_by | P1: kết thúc bằng 'pk'/'-pk' và các field trước khớp alias; P2: rỗng; P3: không kết thúc bằng pk; P4: chỉ ['pk']; P5: field trước không khớp alias | - | số phần tử: 0, 1, 2 |
| data có query | P1: QuerySet | P2: list (không có query) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U208-BB-01 | data có query: P2 | bảng với data=list | table._reflect_data_ordering() | _order_by không đổi | Đúng như kết quả mong đợi | Pass |
| U208-BB-02 | data.data.query.order_by: P1; data có query: P1 | queryset.order_by('title','pk'); cột title order_by_alias 'title' | table._reflect_data_ordering() | _order_by == OrderByTuple(('title',)) | Đúng như kết quả mong đợi | Pass |
| U208-BB-03 | data.data.query.order_by: P3 | queryset.order_by('pk','title') | table._reflect_data_ordering() | _order_by không đổi | Đúng như kết quả mong đợi | Pass |
| U208-BB-04 | data.data.query.order_by: P5 | queryset.order_by('unknown','pk') | table._reflect_data_ordering() | _order_by không đổi (StopIteration được nuốt) | Đúng như kết quả mong đợi | Pass |
