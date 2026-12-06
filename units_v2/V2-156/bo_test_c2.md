# V2-156 · `FunctionOrderMixin.apply_function_ordering` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 87–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-156-WB-01 | `START → 1 → 2 → 6 → EXIT` | L97→L103 (thoát vòng lặp) |
| P2 | V2-156-WB-02 | `START → 1 → 2 → 3 → 5 → 2 → 6 → EXIT` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L102 (Sai) |
| P3 | V2-156-WB-03 | `START → 1 → 2 → 3 → 4 → 5 → 2 → 6 → EXIT` | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L101 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-156-WB-01 | P1 | `test_c2_l97_zero_iterations` | obj = SimpleNamespace(order_function_lookup={}); qs = MagicMock(); result_qs, order_keys = FunctionOrderMixin.apply_function_ordering(obj, qs, False) | assert result_qs is qs; assert order_keys == []; qs.annotate.assert_not_called() | L97→L103 (thoát vòng lặp) | Pass |
| V2-156-WB-02 | P2 | `test_c2_l100_false_ascending_single_iteration` | fn = object(); obj = SimpleNamespace(order_function_lookup={'track__name': fn}); qs1 = MagicMock() (+3 thiết lập) | assert result_qs is qs2; assert order_keys == ['_sort_track_name']; qs1.annotate.assert_called_once_with(_sort_track_name=fn) | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L102 (Sai) | Pass |
| V2-156-WB-03 | P3 | `test_c2_l100_true_descending_multiple_iterations` | fn1, fn2 = (object(), object()); obj = SimpleNamespace(order_function_lookup={'a': fn1, 'b__c': fn2}); qs0 = MagicMock() (+5 thiết lập) | assert result_qs is qs2; assert order_keys == ['-_sort_a', '-_sort_b_c']; qs0.annotate.assert_called_once_with(_sort_a=fn1) (+1 assert) | L97→L103 (thoát vòng lặp); L97→L98 (lặp); L100→L101 (Đúng) | Pass |
