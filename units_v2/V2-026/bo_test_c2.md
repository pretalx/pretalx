# V2-026 · `BulkTagging.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 409–450)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_026_BulkTagging_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-026-WB-01 | `START → 1 → 3 → 5 → 6 → 11 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) |
| P2 | V2-026-WB-02 | `START → 1 → 2 → EXIT` | L410→L411 (Đúng) |
| P3 | V2-026-WB-03 | `START → 1 → 3 → 4 → EXIT` | L410→L414 (Sai); L422→L423 (Đúng) |
| P4 | V2-026-WB-04 | `START → 1 → 3 → 5 → 6 → 7 → 8 → 10 → 6 → 11 → 12 → 13 → 15 → 16 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) |
| P5 | V2-026-WB-05 | `START → 1 → 3 → 5 → 6 → 7 → 9 → 10 → 6 → 11 → 12 → 14 → 15 → 17 → EXIT` | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-026-WB-01 | P1 | `test_bulk_tagging_post_zero_matching_submissions` | rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-MISSING': 'on'}); view = BulkTagging() (+4 thiết lập) | assert view.post(request) == 'get-zero'; assert success_msgs == [] | L410→L414 (Sai); L422→L426 (Sai); L428→L435 (thoát vòng lặp); L435→L447 (Sai); L448→L450 (Sai) | Pass |
| V2-026-WB-02 | P2 | `test_bulk_tagging_post_invalid_form` | rf = RequestFactory(); request = rf.post('/orga/review/tags/'); view = BulkTagging() (+3 thiết lập) | assert view.post(request) == 'get-invalid'; assert len(error_msgs) == 1 | L410→L411 (Đúng) | Pass |
| V2-026-WB-03 | P3 | `test_bulk_tagging_post_no_submissions_selected` | rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'other': 'on', 's-A': 'off'}); view = BulkTagging() (+3 thiết lập) | assert view.post(request) == 'get-empty'; assert len(warning_msgs) == 1 | L410→L414 (Sai); L422→L423 (Đúng) | Pass |
| V2-026-WB-04 | P4 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[add]` | Tham số (action) = 'add'; rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-S1': 'on'}); added = [] (+8 thiết lập) | assert added == ['t1']; assert 'Added tags to 1 proposals.' in success_msgs[0]; assert result.status_code == 302 (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L430 (Đúng); L435→L436 (Đúng); L436→L437 (Đúng); L448→L449 (Đúng) | Pass |
| V2-026-WB-05 | P5 | `test_bulk_tagging_post_applies_tags_and_redirects_or_renders[remove]` | Tham số (action) = 'remove'; rf = RequestFactory(); request = rf.post('/orga/review/tags/', {'s-S1': 'on'}); added = [] (+8 thiết lập) | assert added == ['t1']; assert 'Added tags to 1 proposals.' in success_msgs[0]; assert result.status_code == 302 (+4 assert) | L410→L414 (Sai); L422→L426 (Sai); L428→L429 (lặp); L428→L435 (thoát vòng lặp); L429→L432 (Sai); L435→L436 (Đúng); L436→L441 (Sai); L448→L450 (Sai) | Pass |
