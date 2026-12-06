# V2-329 · `TrackView.delete_handler` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 731–743)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_329_TrackView_delete_handler.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-329-WB-01 | `START → 1 → 3 → 4 → EXIT` | L732→L737 (Sai) |
| P2 | V2-329-WB-02 | `START → 1 → 2 → EXIT` | L732→L733 (Đúng) |
| P3 | V2-329-WB-03 | `START → 1 → 3 → EXIT` | L732→L737 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-329-WB-01 | P1 | `test_v2_329_c2_branch_false_protected_error` | view = TrackView(); view.object = SimpleNamespace(pk=3); view.delete_view = MagicMock(return_value='DEL_VIEW_FALLBACK') (+3 thiết lập) | assert view.delete_handler(req) == 'DEL_VIEW_FALLBACK'; err_mock.assert_called_once(); view.delete_view.assert_called_once_with(req) | L732→L737 (Sai) | Pass |
| V2-329-WB-02 | P2 | `test_v2_329_c2_branch_true_cannot_delete` | view = TrackView(); view.object = SimpleNamespace(pk=1); view.delete_view = MagicMock(return_value='DEL_VIEW') (+2 thiết lập) | assert view.delete_handler(req, 'a', k=2) == 'DEL_VIEW'; err_mock.assert_called_once(); view.delete_view.assert_called_once_with(req, 'a', k=2) | L732→L733 (Đúng) | Pass |
| V2-329-WB-03 | P3 | `test_v2_329_c2_branch_false_super_succeeds` | view = TrackView(); view.object = SimpleNamespace(pk=2); view.delete_view = MagicMock(return_value='DEL_VIEW') (+2 thiết lập) | assert view.delete_handler(req, 'a', k=2) == 'SUPER_OK'; super_mock.assert_called_once_with(req, 'a', k=2) | L732→L737 (Sai) | Pass |
