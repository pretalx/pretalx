# V2-118 · `LanguageWidgetMixin.optgroups` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/widgets.py` (dòng 68–91)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_118_LanguageWidgetMixin_optgroups.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-118-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 5 → 4 → 7 → 5 → 4 → 5 → 6 → EXIT` | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-118-WB-01 | P1 | `test_c2_only_community_choice` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_118_LanguageWidgetMixin_optgroups.py` | L71→L72 (lặp); L71→L84 (thoát vòng lặp); L85→L89 (lặp); L85→L91 (thoát vòng lặp); L89→L85 (Sai); L89→L90 (Đúng) | Pass |
