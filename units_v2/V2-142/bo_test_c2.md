# V2-142 · `SubmissionConfirmView.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 336–343)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_142_SubmissionConfirmView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-142-WB-01 | `START → 1 → 2 → EXIT` | L337→L338 (Đúng) |
| P2 | V2-142-WB-02 | `START → 1 → 3 → 4 → EXIT` | L337→L339 (Sai); L339→L342 (Đúng) |
| P3 | V2-142-WB-03 | `START → 1 → 3 → 5 → EXIT` | L337→L339 (Sai); L339→L343 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-142-WB-01 | P1 | `test_submission_confirm_view_dispatch_anonymous_redirects` | request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=True); resp = user_views.SubmissionConfirmView().dispatch(request) | assert resp.status_code == 302; assert resp.content == b'login' | L337→L338 (Đúng) | Pass |
| V2-142-WB-02 | P2 | `test_submission_confirm_view_dispatch_without_perm_renders_error` | rendered = []; request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: False) (+3 thiết lập) | assert resp.content == b'err'; assert rendered == [('cfp/event/user_submission_confirm_error.html', {})] | L337→L339 (Sai); L339→L342 (Đúng) | Pass |
| V2-142-WB-03 | P3 | `test_submission_confirm_view_dispatch_with_perm_calls_super` | request = RequestFactory().get('/confirm/'); request.user = SimpleNamespace(is_anonymous=False, has_perm=lambda perm, obj: True); view = user_views.SubmissionConfirmView() (+2 thiết lập) | assert resp.content == b'super-ok' | L337→L339 (Sai); L339→L343 (Sai) | Pass |
