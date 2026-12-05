# U092 · `PretalxTable._merge_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/table.py` (dòng 518–528)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U092_PretalxTable__merge_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U092-BB-04 | Biên | new: 0 | - | new=[''], saved=['a','b'] | [] | Đúng như kết quả mong đợi | Pass |
| U092-BB-05 | Biên | new 1 + saved 5 | - | new=['x'], saved=['a','b','c','d','e'] | ['x','b','c','d','e'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-06 | Cận biên | saved: 1 | - | new=['a'], saved=['b'] | ['a'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-07 | Cận biên | saved: 2, new: 1 | - | new=['-a'], saved=['b','c'] | ['-a','c'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-08 | Cận biên | new: 2 | - | new=['a','b'], saved=['c','d'] | ['a','b'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-09 | Cận biên | new 1 + saved 6 | - | new=['x'], saved=['a','b','c','d','e','f'] | ['x','b','c','d','e'] (cắt 5) | Đúng như kết quả mong đợi | Pass |
| U092-BB-10 | Cận biên | new 6, saved 2 | - | new=['a','b','c','d','e','f'], saved=['x','y'] | ['a','b','c','d','e'] | Đúng như kết quả mong đợi | Pass |
| U092-BB-11 | Cận biên | new 6, saved rỗng | - | new=['a','b','c','d','e','f'], saved=[] | kỳ vọng cắt còn 5; thực tế trả 6 phần tử [NGHI LỖI: nhánh saved rỗng không áp MAX_SORT_LEVELS] | XFAIL (NGHI LỖI: nhánh saved rỗng không áp MAX_SORT_LEVELS) | XFAIL |
