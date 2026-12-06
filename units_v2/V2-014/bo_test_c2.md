# V2-014 · `RequestRequire.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 103–158)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_014_RequestRequire___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 26`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-014-WB-01 | `START → 1 → 2 → 3 → 4 → 2 → 12 → 13 → 14 → EXIT ; START → 1 → 2 → 3 → 5 → 2 → 12 → 13 → 14 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 2 → 12 → 13 → 14 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → 2 → 12 → 13 → 14 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) |
| P2 | V2-014-WB-02 | `START → 1 → 2 → 3 → 5 → 2 → 12 → 13 → 15 → 16 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 2 → 12 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 9 → 10 → 11 → 2 → 12 → 13 → 15 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-014-WB-01 | P1 | `test_request_require_init_configures_visibility_lengths_and_tags` | event = _make_event(fields_config={'title': {'visibility': 'required', 'min_length': 5, '…; form = _DummyRequestRequireForm(event=event) | assert 'notes' not in form.fields; assert form.fields['title'].required is True; assert form.fields['title'].widget.is_required is True (+9 assert) | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) | Pass |
| V2-014-WB-02 | P2 | `test_request_require_init_handles_max_only_no_limits_and_no_tags_field` | event_max_only = _make_event(fields_config={'abstract': {'visibility': 'optional', 'max_l…; form_no_tags = _NoTagsForm(event=event_max_only); event_no_limits = _make_event(fields_config={'title': {'visibility': 'optiona… | assert 'data-minlength' not in form_no_tags.fields['abstract'].widget.attrs; assert form_no_tags.fields['abstract'].widget.attrs['data-maxlength'] == 100; assert form_with_tags.fields['tags'].help_text == 'Existing tag … | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) | Pass |
