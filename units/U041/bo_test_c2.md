# U041 · `ProfilePictureField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U041_ProfilePictureField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 26`, `E = 36`, `V(G) = 12`, `C2 = 22/22 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U041-WB-01 | `START → 1 → 3 → 7 → 11 → 17 → 18 → 19 → 18 → 20 → 21 → 20 → 22 → 23 → 22 → 24 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) |
| P2 | U041-WB-02 | `START → 1 → 3 → 4 → 3 → 7 → 4 → 5 → 4 → 6 → 7 → 8 → 9 → 8 → 10 → EXIT` | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) |
| P3 | U041-WB-03 | `START → 1 → 3 → 7 → 11 → 12 → 13 → 12 → 14 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) |
| P4 | U041-WB-04 | `START → 1 → 2 → 1 → 3 → 7 → 11 → 17 → EXIT` | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U041-WB-01 | P1 | Kịch bản dựng trong test: profile picture field clean upload branches | assert exc_no_file.value.code == "required"; assert exc_bad_type.value.code == "invalid"; assert exc_big.value.code == "invalid"; … (+3 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) | Pass |
| U041-WB-02 | P2 | Kịch bản dựng trong test: profile picture field clean keep and remove branches | assert optional_field.clean({"action": "keep"}) is None; assert optional_field.clean({"action": "remove"}) is False; assert exc_keep.value.code == "required"; … (+3 assert) | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) | Pass |
| U041-WB-03 | P3 | Kịch bản dựng trong test: profile picture field clean select branches | assert exc_upload_only.value.code == "invalid"; assert exc_bad_pk.value.code == "invalid"; assert exc_missing.value.code == "invalid"; … (+2 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| U041-WB-04 | P4 | Kịch bản dựng trong test: profile picture field clean non dict and unknown action | assert field.clean("not-a-dict") is None; assert field.clean({"action": "unknown"}) is None | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) | Pass |
