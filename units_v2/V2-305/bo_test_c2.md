# V2-305 · `WriteSessionMailForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/compose.py` (dòng 116–139)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_305_WriteSessionMailForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-305-WB-01 | `START → 1 → 3 → EXIT` | L135→L139 (Sai) |
| P2 | V2-305-WB-02 | `START → 1 → 2 → 3 → EXIT` | L135→L136 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-305-WB-01 | P1 | `test_V2_305_C2_branch_L135_false_single_locale` | form, calls, none_marker = _run_init(monkeypatch, locales=['en'], filtered_submissions=No… | assert form.filtered_submissions is none_marker; assert form.has_filters is False; assert form.fields['subject'].help_text == '' (+1 assert) | L135→L139 (Sai) | Pass |
| V2-305-WB-02 | P2 | `test_V2_305_C2_branch_L135_true_multiple_locales` | custom_qs = ['FILTERED']; form, calls, _ = _run_init(monkeypatch, locales=['en', 'fr'], filtered_submissions=custom… | assert form.filtered_submissions is custom_qs; assert form.has_filters is True; assert calls['order_by'] == 'title' (+4 assert) | L135→L136 (Đúng) | Pass |
