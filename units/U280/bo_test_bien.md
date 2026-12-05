# U280 · `LargeResultSetPaginator.page` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 56–63)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U280_LargeResultSetPaginator_page.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U280-BB-08 | Biên | number: 1 | object_list=25 phần tử, per_page=10 | page(1) | Page.number=1, 10 phần tử (0..9), has_next()=True, start_index=1, end_index=10 | Đúng như kết quả mong đợi | Pass |
| U280-BB-09 | Biên | còn lại = per_page (10) | object_list=20 phần tử, per_page=10 | page(2) | 10 phần tử, has_next()=False | Đúng như kết quả mong đợi | Pass |
| U280-BB-10 | Biên | number: max = 922337203685477581 | object_list=25, per_page=10 | page(922337203685477581) | Ném EmptyPage('That page contains no results') (không lỗi tràn số DB) | Đúng như kết quả mong đợi | Pass |
| U280-BB-11 | Cận biên | number: 0 | object_list=25, per_page=10 | page(0) | Ném EmptyPage('That page number is less than 1') | Đúng như kết quả mong đợi | Pass |
| U280-BB-12 | Cận biên | number: 2 | object_list=25, per_page=10 | page(2) | 10 phần tử (10..19), has_next()=True | Đúng như kết quả mong đợi | Pass |
| U280-BB-13 | Cận biên | còn lại = per_page+1 (11) | object_list=21 phần tử, per_page=10 | page(2) | 10 phần tử, has_next()=True | Đúng như kết quả mong đợi | Pass |
| U280-BB-14 | Cận biên | còn lại = per_page-1 (9) | object_list=19 phần tử, per_page=10 | page(2) | 9 phần tử, has_next()=False | Đúng như kết quả mong đợi | Pass |
| U280-BB-15 | Cận biên | number: max-1 = 922337203685477580 | object_list=25, per_page=10 | page(922337203685477580) | Ném EmptyPage('That page contains no results') | Đúng như kết quả mong đợi | Pass |
| U280-BB-16 | Cận biên | number: max+1 = 922337203685477582 | object_list=25, per_page=10 | page(922337203685477582) | Ném EmptyPage('That page contains no results') từ validate_number | Đúng như kết quả mong đợi | Pass |
