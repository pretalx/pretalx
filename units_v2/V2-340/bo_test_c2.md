# V2-340 · `ComposeMailBaseView.handle_task_success` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 446–459)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_340_ComposeMailBaseView_handle_task_success.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 4`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-340-WB-01 | `START → 1 → 2 → EXIT` | L449→L450 (Đúng) |
| P2 | V2-340-WB-02 | `START → 1 → EXIT` | L449→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-340-WB-01 | P1 | `test_v2_340_c2_branch_true_has_render_failures` | view = ComposeMailBaseView(); req = SimpleNamespace(); super_mock = MagicMock() (+2 thiết lập) | super_mock.assert_called_once_with(req, {'render_failures': 2}); warn_mock.assert_called_once_with(req, 'Could not generate 2 emails, most likely because their sessions have … | L449→L450 (Đúng) | Pass |
| V2-340-WB-02 | P2 | `test_v2_340_c2_branch_false_no_render_failures` | view = ComposeMailBaseView(); req = SimpleNamespace(); super_mock = MagicMock() (+2 thiết lập) | super_mock.assert_called_once_with(req, {}); warn_mock.assert_not_called() | L449→thoát hàm (Sai) | Pass |
