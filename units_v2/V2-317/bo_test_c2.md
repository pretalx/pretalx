# V2-317 · `SubmissionValuesMixin.column_prefetches` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 116–129)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_317_SubmissionValuesMixin_column_prefetches.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-317-WB-01 | `START → 1 → 2 → 3 → EXIT` | L127→L128 (Đúng) |
| P2 | V2-317-WB-02 | `START → 1 → 3 → EXIT` | L127→L129 (Sai) |
| P3 | V2-317-WB-03 | `START → 1 → 3 → EXIT` | L127→L129 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-317-WB-01 | P1 | `test_v2_317_c2_branch_true_appends_slot_prefetch` | sentinel = object(); slot_pf_mock = MagicMock(return_value=sentinel); event = SimpleNamespace(slug='ev') (+2 thiết lập) | assert result == ['tags', 'resources', sentinel]; slot_pf_mock.assert_called_once_with(event) | L127→L128 (Đúng) | Pass |
| V2-317-WB-02 | P2 | `test_v2_317_c2_branch_false_no_event` | slot_pf_mock = MagicMock(); mixin = SimpleNamespace(event=None); result = SubmissionValuesMixin.column_prefetches(mixin, {'room', 'tags'}) | assert result == ['tags']; slot_pf_mock.assert_not_called() | L127→L129 (Sai) | Pass |
| V2-317-WB-03 | P3 | `test_v2_317_c2_branch_false_no_slot_columns` | slot_pf_mock = MagicMock(); mixin = SimpleNamespace(event=SimpleNamespace(slug='ev')); result = SubmissionValuesMixin.column_prefetches(mixin, {'resources'}) | assert result == ['resources']; slot_pf_mock.assert_not_called() | L127→L129 (Sai) | Pass |
