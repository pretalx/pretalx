# V2-073 · `get_image_for_model` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/image.py` (dòng 244–264)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_073_get_image_for_model.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 11`, `E = 14`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-073-WB-01 | `START → 1 → 3 → 5 → 6 → 7 → 9 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) |
| P2 | V2-073-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → EXIT` | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) |
| P3 | V2-073-WB-03 | `START → 1 → 2 → EXIT` | L251→L252 (Đúng) |
| P4 | V2-073-WB-04 | `START → 1 → 3 → 4 → 7 → 9 → EXIT` | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-073-WB-01 | P1 | `test_c2_answer_found` | qs = _patch_model(monkeypatch, 'Answer', SimpleNamespace(answer_file='a.png')) | assert get_image_for_model(model='Answer', pk=2, field='answer_file') == 'a.png'; assert qs.select_related_calls == [('question__event', 'submission', 'speaker', 'review')] | L251→L253 (Sai); L255→L257 (Sai); L257→L258 (Đúng); L262→L264 (Sai) | Pass |
| V2-073-WB-02 | P2 | `test_c2_event_not_found` | qs = _patch_model(monkeypatch, 'Event', None) | assert get_image_for_model(model='Event', pk=3, field='logo') is None; assert qs.select_related_calls == [] | L251→L253 (Sai); L255→L257 (Sai); L257→L261 (Sai); L262→L263 (Đúng) | Pass |
| V2-073-WB-03 | P3 | `test_c2_unknown_model_returns_none` | Gọi `test_c2_unknown_model_returns_none` | assert get_image_for_model(model='NotAModel', pk=1, field='image') is None | L251→L252 (Đúng) | Pass |
| V2-073-WB-04 | P4 | `test_c2_submission_found` | qs = _patch_model(monkeypatch, 'Submission', SimpleNamespace(image='s.png')) | assert get_image_for_model(model='Submission', pk=1, field='image') == 's.png'; assert qs.select_related_calls == [('event',)] | L251→L253 (Sai); L255→L256 (Đúng); L262→L264 (Sai) | Pass |
