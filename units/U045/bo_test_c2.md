# U045 · `activitylog_object_parts` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/log.py` (dòng 504–560)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U045_activitylog_object_parts.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 30`, `E = 42`, `V(G) = 14`, `C2 = 26/26 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U045-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 9 → 11 → 12 → 11 → 16 → 12 → 13 → 12 → 14 → 16 → 17 → 16 → 18 → 19 → 18 → 20 → 21 → 20 → 22 → 23 → 22 → 24 → 25 → 24 → 26 → 27 → 26 → 28 → EXIT` | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U045-WB-01 | P1 | Kịch bản dựng trong test: covers all model and fallback branches | assert log_mod.activitylog_object_parts(SimpleNamespace(content_object=EmptyStr())) == ( "", "/generic/1", "/generic/1", ); assert log_mod.activitylog_object_parts(SimpleNamespace(content_object="other")) == ( "", "", "", ); assert (str(text), url, str(link_text)) == expected | L508→L509 (Đúng); L508→L512 (Sai); L512→L513 (Đúng); L512→L519 (Sai); L519→L520 (Đúng); L519→L523 (Sai); L523→L524 (Đúng); L523→L527 (Sai); L527→L528 (Đúng); L527→L531 (Sai); L531→L532 (Đúng); L531→L538 (Sai); L532→L533 (Đúng); L532→L535 (Sai); L538→L539 (Đúng); L538→L541 (Sai); L541→L542 (Đúng); L541→L545 (Sai); L545→L546 (Đúng); L545→L549 (Sai); L549→L550 (Đúng); L549→L553 (Sai); L553→L554 (Đúng); L553→L557 (Sai); L557→L558 (Đúng); L557→L559 (Sai) | Pass |
