# V2-112 · `Event.named_plugin_locales` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/event/models/event.py` (dòng 514–524)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_112_Event_named_plugin_locales.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-112-WB-01 | `START → 1 → 2 → 1 → 6 → 2 → 1 → 2 → 3 → 4 → 3 → 5 → EXIT` | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-112-WB-01 | P1 | `test_c2_inner_loop_zero_and_both_isinstance_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_112_Event_named_plugin_locales.py` | L518→L519 (lặp); L518→L524 (thoát vòng lặp); L519→L518 (thoát vòng lặp); L519→L520 (lặp); L520→L521 (Đúng); L520→L523 (Sai) | Pass |
