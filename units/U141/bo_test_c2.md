# U141 · `EventWizardPluginForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/interfaces/forms/event.py` (dòng 701–735)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U141_EventWizardPluginForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U141-WB-01 | `START → 2 → 3 → 2 → 4 → 5 → 4 → 6 → 7 → 6 → 8 → EXIT` | L716→L717 (lặp); L716→L721 (thoát vòng lặp); L721→L722 (Đúng); L721→L723 (Sai); L724→L725 (Đúng); L724→L729 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U141-WB-01 | P1 | Kịch bản dựng trong test: event wizard plugin form init handles empty and copied plugins | assert "plugins" not in empty_form.fields; assert plain_form.fields["plugins"].initial == []; assert copied_form.fields["plugins"].initial == ["plugin.two"] | L716→L717 (lặp); L716→L721 (thoát vòng lặp); L721→L722 (Đúng); L721→L723 (Sai); L724→L725 (Đúng); L724→L729 (Sai) | Pass |
