# V2-007 · `ProfilePictureField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 36`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-007-WB-01 | `START → 1 → 3 → 4 → 8 → 12 → 16 → 17 → 18 → 17 → 19 → 20 → 21 → 20 → 22 → 23 → 22 → 24 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) |
| P2 | V2-007-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 8 → 5 → 6 → 5 → 7 → 8 → 9 → 10 → 9 → 11 → EXIT` | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) |
| P3 | V2-007-WB-03 | `START → 1 → 3 → 4 → 8 → 12 → 13 → 14 → 13 → 15 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) |
| P4 | V2-007-WB-04 | `START → 1 → 2 → 1 → 3 → 4 → 8 → 12 → 16 → EXIT` | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-007-WB-01 | P1 | `test_profile_picture_field_clean_upload_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_007_ProfilePictureField_clean.py` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) | Pass |
| V2-007-WB-02 | P2 | `test_profile_picture_field_clean_keep_and_remove_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_007_ProfilePictureField_clean.py` | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) | Pass |
| V2-007-WB-03 | P3 | `test_profile_picture_field_clean_select_branches` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_007_ProfilePictureField_clean.py` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| V2-007-WB-04 | P4 | `test_profile_picture_field_clean_non_dict_and_unknown_action` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_007_ProfilePictureField_clean.py` | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) | Pass |
