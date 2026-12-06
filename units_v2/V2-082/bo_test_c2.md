# V2-082 · `MailTemplateForm.grouped_placeholders` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/interfaces/forms/template.py` (dòng 35–49)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_082_MailTemplateForm_grouped_placeholders.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 12`, `E = 15`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-082-WB-01 | `START → 1 → 2 → 10 → EXIT` | L39→L49 (thoát vòng lặp) |
| P2 | V2-082-WB-02 | `START → 1 → 2 → 3 → 4 → 2 → 10 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 6 → 9 → 2 → 10 → EXIT ; START → 1 → 2 → 3 → 5 → 6 → 7 → 8 → 2 → 10 → EXIT` | L39→L40 (lặp); L39→L49 (thoát vòng lặp); L40→L41 (Đúng); L40→L42 (Sai); L43→L44 (lặp); L43→L48 (thoát vòng lặp); L44→L43 (Sai); L44→L45 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-082-WB-01 | P1 | `test_V2_082_C2_empty_loop_exit` | form = SimpleNamespace(event='EV', get_valid_placeholders=lambda ignore_data=True: {}) | assert dict(MailTemplateForm.grouped_placeholders.func(form)) == {} | L39→L49 (thoát vòng lặp) | Pass |
| V2-082-WB-02 | P2 | `test_V2_082_C2_all_branches_visible_invisible_match_and_else` | p_hidden = _ph(False, ['slot'], 'hidden'); p_event = _ph(True, ['event'], '<i>e</i>'); p_other = _ph(True, ['custom'], 'o') (+2 thiết lập) | assert dict(res) == {'event': [p_event], 'other': [p_other]}; assert p_event.rendered_sample == '&lt;i&gt;e&lt;/i&gt;'; assert p_other.rendered_sample == 'o' | L39→L40 (lặp); L39→L49 (thoát vòng lặp); L40→L41 (Đúng); L40→L42 (Sai); L43→L44 (lặp); L43→L48 (thoát vòng lặp); L44→L43 (Sai); L44→L45 (Đúng) | Pass |
