# V2-182 · `ReviewSubmission.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 693–706)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_182_ReviewSubmission_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-182-WB-01 | `START → 1 → 2 → EXIT` | L695→L696 (Đúng) |
| P2 | V2-182-WB-02 | `START → 1 → 3 → 4 → EXIT` | L695→L700 (Sai); L700→L701 (Đúng) |
| P3 | V2-182-WB-03 | `START → 1 → 3 → 5 → EXIT` | L695→L700 (Sai); L700→L706 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-182-WB-01 | P1 | `test_review_submission_post_abstain` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'abstain'}); request.user = SimpleNamespace(pk=1) (+6 thiết lập) | assert calls == [{'user': request.user, 'submission': view.submission}]; assert response.status_code == 302; assert response.url == '/orga/review/next/' | L695→L696 (Đúng) | Pass |
| V2-182-WB-02 | P2 | `test_review_submission_post_skip_for_now` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'skip_for_now'}); request.event = SimpleNamespace(slug='conf') (+6 thiết lập) | assert request.session['conf_ignored_reviews'] == [42]; assert response.status_code == 302; assert response.url == '/orga/review/next/' | L695→L700 (Sai); L700→L701 (Đúng) | Pass |
| V2-182-WB-03 | P3 | `test_review_submission_post_delegates_to_super` | rf = RequestFactory(); request = rf.post('/orga/review/S1/', {'review_submit': 'save'}); view = ReviewSubmission() (+2 thiết lập) | assert view.post(request) == 'super-post' | L695→L700 (Sai); L700→L706 (Sai) | Pass |
