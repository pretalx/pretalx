# V2-088 · `ReviewSubmission.get_success_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 708–733)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_088_ReviewSubmission_get_success_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-088-WB-01 | `START → 1 → 2 → EXIT` | L710→L711 (Đúng) |
| P2 | V2-088-WB-02 | `START → 1 → 3 → 7 → 8 → EXIT` | L710→L714 (Sai); L720→L729 (Sai); L730→L731 (Đúng) |
| P3 | V2-088-WB-03 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → EXIT` | L710→L714 (Sai); L720→L725 (Đúng); L726→L727 (Đúng); L730→L731 (Đúng) |
| P4 | V2-088-WB-04 | `START → 1 → 3 → 4 → 6 → 7 → 9 → EXIT` | L710→L714 (Sai); L720→L725 (Đúng); L726→L728 (Sai); L730→L732 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-088-WB-01 | P1 | `test_c2_branch_L710_true_save_returns_immediately` | view = _make_view('save') | assert ReviewSubmission.get_success_url(view) == '/orga/sub/1/reviews/' | L710→L711 (Đúng) | Pass |
| V2-088-WB-02 | P2 | `test_c2_branch_L710_false_L720_false_L730_true` | view = _make_view('save_and_next', ignored=[1]); qs = FakeQuerySet([_make_sub(2)]); url = ReviewSubmission.get_success_url(view) | assert url == '/orga/sub/2/reviews/'; assert view.request.session['ev_ignored_reviews'] == [1] | L710→L714 (Sai); L720→L729 (Sai); L730→L731 (Đúng) | Pass |
| V2-088-WB-03 | P3 | `test_c2_branch_L720_true_L726_true_L730_true` | view = _make_view('skip_for_now', ignored=[1, 2], submission_pk=1); qs = FakeQuerySet([_make_sub(2)]); url = ReviewSubmission.get_success_url(view) | assert url == '/orga/sub/2/reviews/'; assert view.request.session['ev_ignored_reviews'] == [1]; assert qs.exclude_calls == [[1, 2], [1]] | L710→L714 (Sai); L720→L725 (Đúng); L726→L727 (Đúng); L730→L731 (Đúng) | Pass |
| V2-088-WB-04 | P4 | `test_c2_branch_L720_true_L726_false_L730_false` | view = _make_view('save_and_next', ignored=[]); qs = FakeQuerySet([]); msg_mock = MagicMock() (+1 thiết lập) | assert url == '/orga/reviews/'; assert view.request.session['ev_ignored_reviews'] == []; assert qs.exclude_calls == [[]] (+1 assert) | L710→L714 (Sai); L720→L725 (Đúng); L726→L728 (Sai); L730→L732 (Sai) | Pass |
