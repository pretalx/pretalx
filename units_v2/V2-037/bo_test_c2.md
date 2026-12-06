# V2-037 · `BulkReview.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 342–375)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_037_BulkReview_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)
- Số ca kiểm thử thực tế: **6 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-037-WB-01 | `START → 1 → 5 → 6 → 8 → 10 → 14 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L364 (Sai) |
| P2 | V2-037-WB-02 | `START → 1 → 5 → 6 → 8 → 9 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L362 (Đúng) |
| P3 | V2-037-WB-03 | `START → 1 → 2 → 3 → EXIT` | L345→L346 (Đúng); L346→L347 (Đúng) |
| P4 | V2-037-WB-04 | `START → 1 → 2 → 4 → EXIT` | L345→L346 (Đúng); L346→L348 (Sai) |
| P5 | V2-037-WB-05 | `START → 1 → 5 → 11 → 12 → EXIT ; START → 1 → 5 → 11 → 13 → 14 → EXIT` | L345→L351 (Sai); L358→L366 (Sai); L366→L367 (Đúng); L366→L369 (Sai) |
| P6 | V2-037-WB-06 | `START → 1 → 5 → 6 → 7 → 8 → 10 → 14 → EXIT` | L345→L351 (Sai); L358→L359 (Đúng); L359→L360 (Đúng); L361→L364 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-037-WB-01 | P1 | `test_bulk_review_post_valid_htmx[False]` | Tham số (has_changed) = True; submission = SimpleNamespace(code='S1'); view, request = _make_bulk_review_view(submission, htmx=True); saved = [] (+4 thiết lập) | assert result == 'htmx-row'; assert saved == ([True] if has_changed else []); assert rendered[0][1]['row']['state'] == 'saved' | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L364 (Sai) | Pass |
| V2-037-WB-02 | P2 | `test_bulk_review_post_valid_non_htmx` | submission = SimpleNamespace(code='S1'); view, request = _make_bulk_review_view(submission, htmx=False); form = SimpleNamespace(is_valid=lambda: True, has_changed=lambda: False, save=lambda: Non… (+3 thiết lập) | assert len(success_msgs) == 1; assert response.status_code == 302 | L345→L351 (Sai); L358→L359 (Đúng); L359→L361 (Sai); L361→L362 (Đúng) | Pass |
| V2-037-WB-03 | P3 | `test_bulk_review_post_missing_submission_htmx` | view, request = _make_bulk_review_view(None, htmx=True); response = view.post(request) | assert response.status_code == 404 | L345→L346 (Đúng); L346→L347 (Đúng) | Pass |
| V2-037-WB-04 | P4 | `test_bulk_review_post_missing_submission_non_htmx` | view, request = _make_bulk_review_view(None, htmx=False); error_msgs = []; response = view.post(request) | assert len(error_msgs) == 1; assert response.status_code == 302; assert response.url == '/orga/review/bulk/' | L345→L346 (Đúng); L346→L348 (Sai) | Pass |
| V2-037-WB-05 | P5 | `test_bulk_review_post_invalid_htmx_and_non_htmx` | submission = SimpleNamespace(code='S1'); form = SimpleNamespace(is_valid=lambda: False); view_htmx, req_htmx = _make_bulk_review_view(submission, htmx=True) (+6 thiết lập) | assert view_htmx.post(req_htmx) == 'err-row'; assert rendered[0]['row']['state'] == 'error'; assert len(error_msgs) == 1 (+1 assert) | L345→L351 (Sai); L358→L366 (Sai); L366→L367 (Đúng); L366→L369 (Sai) | Pass |
| V2-037-WB-06 | P6 | `test_bulk_review_post_valid_htmx[True]` | Tham số (has_changed) = False; submission = SimpleNamespace(code='S1'); view, request = _make_bulk_review_view(submission, htmx=True); saved = [] (+4 thiết lập) | assert result == 'htmx-row'; assert saved == ([True] if has_changed else []); assert rendered[0][1]['row']['state'] == 'saved' | L345→L351 (Sai); L358→L359 (Đúng); L359→L360 (Đúng); L361→L364 (Sai) | Pass |
