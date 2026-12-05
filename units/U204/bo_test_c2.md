# U204 · `I18nLabelMixin.id_for_label` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 230–241)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U204_I18nLabelMixin_id_for_label.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U204-WB-01 | `START → 1 → 2 → EXIT` | L239→L240 (Đúng) |
| P2 | U204-WB-02 | `START → 1 → 3 → EXIT` | L239→L241 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U204-WB-01 | P1 | locales=[]; enabled_locales={'en'}; id_='id_title' | expected='' ¦ assert mixin.id_for_label(id_) == expected | L239→L240 (Đúng) | Pass |
| U204-WB-02 | P2 | locales=['de', 'en']; enabled_locales={'en'}; id_='id_title' | expected='id_title_1' ¦ assert mixin.id_for_label(id_) == expected | L239→L241 (Sai) | Pass |
