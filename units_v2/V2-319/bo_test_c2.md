# V2-319 · `ReviewTable.submissions_reviewed` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/tables/submission.py` (dòng 753–758)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_319_ReviewTable_submissions_reviewed.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-319-WB-01 | `START → 1 → 2 → EXIT` | L754→L755 (Đúng) |
| P2 | V2-319-WB-02 | `START → 1 → 3 → EXIT` | L754→L756 (Sai) |
| P3 | V2-319-WB-03 | `START → 1 → 2 → EXIT` | L754→L755 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-319-WB-01 | P1 | `test_v2_319_c2_branch_true_user_without_pk` | objects_mock = MagicMock(); objects_mock.none.return_value = []; table = ReviewTable.__new__(ReviewTable) (+2 thiết lập) | assert table.submissions_reviewed == []; objects_mock.none.assert_called_once_with(); objects_mock.filter.assert_not_called() | L754→L755 (Đúng) | Pass |
| V2-319-WB-02 | P2 | `test_v2_319_c2_branch_false_authenticated_user` | filtered_qs = MagicMock(); filtered_qs.values_list.return_value = [7, 8]; objects_mock = MagicMock() (+6 thiết lập) | assert table.submissions_reviewed == [7, 8]; objects_mock.filter.assert_called_once_with(user=user, submission__event=event); filtered_qs.values_list.assert_called_once_with('submission_id', flat=True) | L754→L756 (Sai) | Pass |
| V2-319-WB-03 | P3 | `test_v2_319_c2_branch_true_no_user` | objects_mock = MagicMock(); objects_mock.none.return_value = []; table = ReviewTable.__new__(ReviewTable) (+2 thiết lập) | assert table.submissions_reviewed == []; objects_mock.none.assert_called_once_with(); objects_mock.filter.assert_not_called() | L754→L755 (Đúng) | Pass |
