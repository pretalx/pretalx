# V2-063 · `CfPForm.clean_count_length_in` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/cfp.py` (dòng 103–128)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_063_CfPForm_clean_count_length_in.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 16`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-063-WB-01 | `START → 1 → 2 → EXIT` | L105→L106 (Đúng) |
| P2 | V2-063-WB-02 | `START → 1 → 3 → 10 → EXIT` | L105→L109 (Sai); L109→L128 (thoát vòng lặp) |
| P3 | V2-063-WB-03 | `START → 1 → 3 → 4 → 5 → 3 → 10 → EXIT ; START → 1 → 3 → 4 → 6 → 7 → 3 → 10 → EXIT ; START → 1 → 3 → 4 → 6 → 8 → 3 → 10 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) |
| P4 | V2-063-WB-04 | `START → 1 → 3 → 4 → 6 → 8 → 9 → EXIT` | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-063-WB-01 | P1 | `test_c2_non_chars_returns_immediately` | form = _make_form('words', {'title': {'max_length': 999}}) | assert CfPForm.clean_count_length_in(form) == 'words' | L105→L106 (Đúng) | Pass |
| V2-063-WB-02 | P2 | `test_c2_chars_empty_fields_zero_iterations` | form = _make_form('chars', {}) | assert CfPForm.clean_count_length_in(form) == 'chars' | L105→L109 (Sai); L109→L128 (thoát vòng lặp) | Pass |
| V2-063-WB-03 | P3 | `test_c2_chars_multiple_fields_skip_and_valid` | field_map = {'abstract': SimpleNamespace(max_length=None, verbose_name='Abstract'), 'titl…; form = _make_form('chars', {'not_configurable': {'max_length': 999}, 'abstract': {'max_le… | assert CfPForm.clean_count_length_in(form) == 'chars' | L105→L109 (Sai); L109→L110 (lặp); L109→L128 (thoát vòng lặp); L110→L111 (Đúng); L110→L112 (Sai); L113→L114 (Đúng); L113→L115 (Sai); L116→L109 (Sai) | Pass |
| V2-063-WB-04 | P4 | `test_c2_chars_length_exceeds_raises_validation_error` | form = _make_form('chars', {'title': {'min_length': 0, 'max_length': 201}}); CfPForm.clean_count_length_in(form) | Ném ngoại lệ (pytest.raises(forms.ValidationError)) | L105→L109 (Sai); L109→L110 (lặp); L110→L112 (Sai); L113→L115 (Sai); L116→L117 (Đúng) | Pass |
