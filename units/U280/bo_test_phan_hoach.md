# U280 · `LargeResultSetPaginator.page` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 56–63)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U280_LargeResultSetPaginator_page.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| number | P1: số nguyên trong [1, max_page_number] có dữ liệu; P2: trang 1 rỗng (cho phép) | P3: < 1; P4: không phải số nguyên; P5: > max_page_number; P6: >1 nhưng không có dữ liệu | 0, 1, 2, nom=2, max-1, max=(2**63-1)//10+1=922337203685477581, max+1 (per_page=10) |
| số object còn lại kể từ trang | P1: > per_page -> has_next=True; P2: <= per_page -> has_next=False | - | per_page-1=9, per_page=10, per_page+1=11 phần tử còn lại |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U280-BB-01 | number: P1; số object còn lại kể từ trang: P1 | object_list=50 phần tử, per_page=10 | page(2) | Page.number=2, 10 phần tử (10..19), has_next()=True | Đúng như kết quả mong đợi | Pass |
| U280-BB-02 | number: P1; số object còn lại kể từ trang: P2 | object_list=25 phần tử, per_page=10 | page(3) | 5 phần tử, has_next()=False, end_index=25 | Đúng như kết quả mong đợi | Pass |
| U280-BB-03 | number: P2; số object còn lại kể từ trang: P2 | object_list rỗng, per_page=10 | page(1) | Page rỗng, has_next()=False, start_index()=0 | Đúng như kết quả mong đợi | Pass |
| U280-BB-04 | number: P3 | object_list=25, per_page=10 | page(-1) | Ném EmptyPage('That page number is less than 1') | Đúng như kết quả mong đợi | Pass |
| U280-BB-05 | number: P4 | object_list=25, per_page=10 | page('abc') và page(1.5) | Ném PageNotAnInteger('That page number is not an integer') | Đúng như kết quả mong đợi | Pass |
| U280-BB-06 | number: P5 | object_list=25, per_page=10 | page(10**18) | Ném EmptyPage('That page contains no results') từ validate_number (vượt max_page_number) | Đúng như kết quả mong đợi | Pass |
| U280-BB-07 | number: P6 | object_list=25, per_page=10 | page(4) | Ném EmptyPage('That page contains no results') | Đúng như kết quả mong đợi | Pass |
