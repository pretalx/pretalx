# U061 · `RequestRequire.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 103–158)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U061_RequestRequire___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 18`, `E = 26`, `V(G) = 10`, `C2 = 18/18 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U061-WB-01 | `START → 2 → 3 → 2 → 12 → 3 → 5 → 2 → 5 → 6 → 2 → 6 → 7 → 9 → 10 → 12 → 13 → 12 → EXIT → 13 → 15 → 16 → 15 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) |
| P2 | U061-WB-02 | `START → 2 → 3 → 2 → 12 → 3 → 4 → 3 → 5 → 2 → 5 → 6 → 7 → 8 → 9 → 10 → 9 → 11 → 12 → 13 → 14 → EXIT` | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U061-WB-01 | P1 | Kịch bản dựng trong test: request require init handles max only no limits and no tags field | assert "data-minlength" not in form_no_tags.fields["abstract"].widget.attrs; assert form_no_tags.fields["abstract"].widget.attrs["data-maxlength"] == 100; assert form_with_tags.fields["tags"].help_text == "Existing tag help"; … (+1 assert) | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L106 (Sai); L117→L118 (Đúng); L118→L120 (Sai); L120→L121 (Đúng); L138→L139 (Đúng); L138→thoát hàm (Sai); L143→L157 (Sai); L157→L158 (Đúng); L157→thoát hàm (Sai) | Pass |
| U061-WB-02 | P2 | Kịch bản dựng trong test: request require init configures visibility lengths and tags | assert "notes" not in form.fields; assert form.fields["title"].required is True; assert form.fields["title"].widget.is_required is True; … (+9 assert) | L106→L107 (lặp); L106→L138 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L112→L106 (Sai); L112→L113 (Đúng); L117→L118 (Đúng); L118→L119 (Đúng); L120→L121 (Đúng); L120→L122 (Sai); L138→L139 (Đúng); L143→L144 (Đúng) | Pass |
