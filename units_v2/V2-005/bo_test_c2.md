# V2-005 · `activitylog_object_parts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 504–560)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_005_activitylog_object_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 30`, `E = 42`, `V(G) = 14`, `C2 = 26/26 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-005-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 15 → 12 → 13 → 12 → 14 → 15 → 16 → 15 → 17 → 18 → 17 → 19 → 20 → 19 → 21 → 22 → 21 → 23 → 24 → 23 → 25 → 26 → 25 → 27 → EXIT` | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-005-WB-01 | P1 | `test_activitylog_object_parts_covers_all_model_and_fallback_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_005_activitylog_object_parts.py` | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) | Pass |
