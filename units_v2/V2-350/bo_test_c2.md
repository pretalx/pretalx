# V2-350 · `SubmissionViewMixin.submission_comment_count` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 169–175)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_350_SubmissionViewMixin_submission_comment_count.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-350-WB-01 | `START → 1 → 2 → EXIT` | L170→L175 (Đúng) |
| P2 | V2-350-WB-02 | `START → 1 → EXIT` | L170→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-350-WB-01 | P1 | `test_c2_branch_L170_to_L175_true` | count_mock = MagicMock(return_value=7); view = SubmissionViewMixin(); view.submission = SimpleNamespace(pk=1, comments=SimpleNamespace(count=count_mock)) (+1 thiết lập) | assert view.submission_comment_count == 7; count_mock.assert_called_once_with() | L170→L175 (Đúng) | Pass |
| V2-350-WB-02 | P2 | `test_c2_branch_L170_to_exit_false` | Gọi `test_c2_branch_L170_to_exit_false` | assert view.submission_comment_count is None | L170→thoát hàm (Sai) | Pass |
