# V2-050 · `ProfilePictureWidget.picture_options` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 700–745)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_050_ProfilePictureWidget_picture_options.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-050-WB-01 | `START → 1 → 2 → 4 → 5 → 6 → 7 → 6 → 13 → 8 → 9 → 8 → 10 → 11 → 10 → 12 → EXIT` | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) |
| P2 | V2-050-WB-02 | `START → 1 → 2 → 1 → 3 → 4 → 13 → EXIT` | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-050-WB-01 | P1 | `test_profile_picture_widget_picture_options_lists_other_pictures` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_050_ProfilePictureWidget_picture_options.py` | L702→L703 (Đúng); L713→L714 (Đúng); L723→L724 (lặp); L723→L745 (thoát vòng lặp); L728→L729 (Đúng); L728→L731 (Sai); L731→L732 (Đúng); L731→L734 (Sai) | Pass |
| V2-050-WB-02 | P2 | `test_profile_picture_widget_picture_options_without_user_or_upload_only` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_050_ProfilePictureWidget_picture_options.py` | L702→L703 (Đúng); L702→L712 (Sai); L713→L745 (Sai) | Pass |
