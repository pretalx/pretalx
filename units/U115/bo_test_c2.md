# U115 · `EnhancedSelectMixin.create_option` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 311–328)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U115_EnhancedSelectMixin_create_option.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 13`, `V(G) = 5`, `C2 = 8/8 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U115-WB-01 | `START → 1 → 2 → 3 → 2 → 4 → 5 → 4 → 8 → EXIT` | L317→L318 (Đúng); L318→L321 (Đúng); L318→L322 (Sai); L322→L325 (Đúng); L322→L328 (Sai) |
| P2 | U115-WB-02 | `START → 1 → 6 → 7 → EXIT` | L317→L326 (Sai); L326→L327 (Đúng) |
| P3 | U115-WB-03 | `START → 1 → 6 → 8 → EXIT` | L317→L326 (Sai); L326→L328 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U115-WB-01 | P1 | Kịch bản dựng trong test: enhanced select mixin create option with instance fields | assert opt_both["attrs"]["data-description"] == "Desc"; assert opt_both["attrs"]["data-color"] == "#fff"; assert "data-description" not in opt_empty["attrs"]; … (+3 assert) | L317→L318 (Đúng); L318→L321 (Đúng); L318→L322 (Sai); L322→L325 (Đúng); L322→L328 (Sai) | Pass |
| U115-WB-02 | P2 | value=''; color_field=<function <lambda> at 0x00000229EA73A340> | expected_color='c-' ¦ assert "data-color" not in option["attrs"]; assert option["attrs"]["data-color"] == expected_color | L317→L326 (Sai); L326→L327 (Đúng) | Pass |
| U115-WB-03 | P3 | value='plain'; color_field='color_attr' | expected_color=None ¦ assert "data-color" not in option["attrs"]; assert option["attrs"]["data-color"] == expected_color | L317→L326 (Sai); L326→L328 (Sai) | Pass |
