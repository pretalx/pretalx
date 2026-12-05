# V2-156 · `FunctionOrderMixin.apply_function_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 87–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-156-BB-06 | Biên | `len(order_function_lookup) = 0` (min, vòng lặp 0 lần) | `self.order_function_lookup = {}` | `apply_function_ordering(self, qs, True)` | `(qs, [])`, 0 lần gọi `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-07 | Cận biên | `len(order_function_lookup) = 1` (min+1, vòng lặp 1 lần) | `self.order_function_lookup = {'name': fn1}` | `apply_function_ordering(self, qs, False)` | `order_keys == ['_sort_name']`, 1 lần gọi `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-08 | Cận biên | `len(order_function_lookup) = 2` (nhiều phần tử, vòng lặp 2 lần) | `self.order_function_lookup = {'first': fn1, 'second__val': fn2}` | `apply_function_ordering(self, qs, True)` | `order_keys == ['-_sort_first', '-_sort_second_val']`, 2 lần gọi `annotate` nối tiếp | Đúng như kết quả mong đợi | Pass |
