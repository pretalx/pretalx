# V2-169 · `EventForm.clean_custom_domain` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 277–291)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_169_EventForm_clean_custom_domain.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-169-WB-01 | `START → 1 → 2 → EXIT` | L281→L282 (Đúng) |
| P2 | V2-169-WB-02 | `START → 1 → 3 → 4 → 5 → EXIT` | L281→L283 (Sai); L285→L286 (Đúng) |
| P3 | V2-169-WB-03 | `START → 1 → 3 → 5 → EXIT` | L281→L283 (Sai); L285→L291 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-169-WB-01 | P1 | `test_c2_branch_unchanged` | form = SimpleNamespace(cleaned_data={'custom_domain': 'HTTPS://CONF.TEST'}, initial={'cus… | assert EventForm.clean_custom_domain(form) == 'https://conf.test'; assert not hasattr(form, 'custom_domain_warning') | L281→L282 (Đúng) | Pass |
| V2-169-WB-02 | P2 | `test_c2_branch_changed_not_pointing` | form = SimpleNamespace(cleaned_data={'custom_domain': 'https://a.test'}, initial={'custom… | assert EventForm.clean_custom_domain(form) == 'https://a.test'; assert hasattr(form, 'custom_domain_warning') | L281→L283 (Sai); L285→L286 (Đúng) | Pass |
| V2-169-WB-03 | P3 | `test_c2_branch_changed_pointing_or_empty` | form1 = SimpleNamespace(cleaned_data={'custom_domain': 'https://ok.test'}, initial={}); form2 = SimpleNamespace(cleaned_data={'custom_domain': ''}, initial={'custom_domain': 'ht… | assert EventForm.clean_custom_domain(form1) == 'https://ok.test'; assert not hasattr(form1, 'custom_domain_warning'); assert EventForm.clean_custom_domain(form2) == '' (+1 assert) | L281→L283 (Sai); L285→L291 (Sai) | Pass |
