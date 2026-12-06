# V2-120 · `ReviewSubmission.form_valid` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/review.py` (dòng 679–691)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_120_ReviewSubmission_form_valid.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-120-WB-01 | `START → 1 → 2 → EXIT` | L680→L681 (Đúng) |
| P2 | V2-120-WB-02 | `START → 1 → 3 → 4 → EXIT` | L680→L683 (Sai); L683→L684 (Đúng) |
| P3 | V2-120-WB-03 | `START → 1 → 3 → 5 → 6 → 7 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) |
| P4 | V2-120-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-120-WB-01 | P1 | `test_review_submission_form_valid_invalid_qform` | view = ReviewSubmission(); view.request = SimpleNamespace(); view.qform = SimpleNamespace(is_valid=lambda: False) (+3 thiết lập) | assert view.form_valid(form) == ('invalid', form); assert len(error_msgs) == 1 | L680→L681 (Đúng) | Pass |
| V2-120-WB-02 | P2 | `test_review_submission_form_valid_invalid_tags_form` | view = ReviewSubmission(); view.request = SimpleNamespace(); view.qform = SimpleNamespace(is_valid=lambda: True) (+4 thiết lập) | assert view.form_valid(form) == ('invalid', form); assert len(error_msgs) == 1 | L680→L683 (Sai); L683→L684 (Đúng) | Pass |
| V2-120-WB-03 | P3 | `test_review_submission_form_valid_saves_qform_and_optional_tags[True]` | Tham số (has_tags_form) = True; saved = []; view = ReviewSubmission(); view.request = SimpleNamespace() (+5 thiết lập) | assert result == 'super-valid'; assert view.qform.review is form.instance; assert saved == (['qform', 'tags'] if has_tags_form else ['qform']) | L680→L683 (Sai); L683→L686 (Sai); L689→L690 (Đúng) | Pass |
| V2-120-WB-04 | P4 | `test_review_submission_form_valid_saves_qform_and_optional_tags[False]` | Tham số (has_tags_form) = False; saved = []; view = ReviewSubmission(); view.request = SimpleNamespace() (+5 thiết lập) | assert result == 'super-valid'; assert view.qform.review is form.instance; assert saved == (['qform', 'tags'] if has_tags_form else ['qform']) | L680→L683 (Sai); L683→L686 (Sai); L689→L691 (Sai) | Pass |
