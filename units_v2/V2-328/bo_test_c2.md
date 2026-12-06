# V2-328 · `SubmissionTypeView.delete_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 651–665)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_328_SubmissionTypeView_delete_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-328-WB-01 | `START → 1 → 3 → EXIT` | L652→L658 (Sai) |
| P2 | V2-328-WB-02 | `START → 1 → 3 → 4 → EXIT` | L652→L658 (Sai) |
| P3 | V2-328-WB-03 | `START → 1 → 2 → EXIT` | L652→L653 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-328-WB-01 | P1 | `test_v2_328_c2_branch_false_super_succeeds` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'SUPER_OK'; msg_error.assert_not_called(); view.delete_view.assert_not_called() | L652→L658 (Sai) | Pass |
| V2-328-WB-02 | P2 | `test_v2_328_c2_branch_except_protected_error` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'FALLBACK_VIEW'; msg_error.assert_called_once(); view.delete_view.assert_called_once_with(request) | L652→L658 (Sai) | Pass |
| V2-328-WB-03 | P3 | `test_v2_328_c2_branch_true_cannot_delete` | msg_error = MagicMock(); view = SubmissionTypeView.__new__(SubmissionTypeView); view.object = SimpleNamespace() (+2 thiết lập) | assert view.delete_handler(request) == 'DELETE_VIEW'; msg_error.assert_called_once(); view.delete_view.assert_called_once_with(request) | L652→L653 (Đúng) | Pass |
