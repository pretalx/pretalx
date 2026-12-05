# U128 · `CfPFlow.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/flow.py` (dòng 45–65)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U128_CfPFlow___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 13`, `E = 15`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U128-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 7 → 8 → 7 → 9 → EXIT` | L51→L52 (lặp); L51→L56 (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai); L58→L59 (lặp); L58→L60 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U128-WB-01 | P1 | Kịch bản dựng trong test: cfp flow init links default and signal steps and logs errors | assert warnings == ["plugin failure"]; assert list(cfp_flow.steps_dict.keys()) == [ "default_low", "plugin_mid", "default_high", ]; assert low._previous is None; … (+5 assert) | L51→L52 (lặp); L51→L56 (thoát vòng lặp); L52→L53 (Đúng); L52→L55 (Sai); L58→L59 (lặp); L58→L60 (thoát vòng lặp) | Pass |
