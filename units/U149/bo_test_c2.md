# U149 · `CfPFormMixin._update_cfp_texts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/forms.py` (dòng 77–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U149_CfPFormMixin__update_cfp_texts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U149-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → EXIT` | L79→L80 (Đúng); L79→L81 (Sai); L83→L84 (Đúng); L83→L89 (Sai); L89→L90 (Đúng); L89→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U149-WB-01 | P1 | Kịch bản dựng trong test: cfp form mixin update cfp texts early returns and updates | assert form.fields["title"].label == "Custom Title"; assert "Custom" in str(form.fields["title"].help_text); assert form.fields["notes"].label == "Default Notes"; … (+1 assert) | L79→L80 (Đúng); L79→L81 (Sai); L83→L84 (Đúng); L83→L89 (Sai); L89→L90 (Đúng); L89→thoát hàm (Sai) | Pass |
