# V2-007 · `ProfilePictureField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 291–350)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_007_ProfilePictureField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 27`, `E = 39`, `V(G) = 14`, `C2 = 22/22 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-007-WB-01 | `START → 1 → 3 → 7 → 11 → 12 → 13 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 15 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 16 → 17 → EXIT ; START → 1 → 3 → 7 → 11 → 12 → 14 → 16 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) |
| P2 | V2-007-WB-02 | `START → 1 → 3 → 7 → 11 → 18 → 19 → 20 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 22 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 23 → 24 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → 19 → 21 → 23 → 25 → EXIT` | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) |
| P3 | V2-007-WB-03 | `START → 1 → 2 → EXIT ; START → 1 → 3 → 7 → 11 → 18 → EXIT` | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) |
| P4 | V2-007-WB-04 | `START → 1 → 3 → 4 → 5 → EXIT ; START → 1 → 3 → 7 → 8 → 9 → EXIT ; START → 1 → 3 → 4 → 6 → EXIT ; START → 1 → 3 → 7 → 8 → 10 → EXIT` | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-007-WB-01 | P1 | `test_profile_picture_field_clean_select_branches` | user = SimpleNamespace(pk=7); upload_only_field = ProfilePictureField(user=user, upload_only=True); upload_only_field.clean({'action': 'select_1'}) (+4 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc_upload_only.value.code == 'invalid'; assert exc_bad_pk.value.code == 'invalid' (+2 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L313 (Đúng); L313→L314 (Đúng); L313→L315 (Sai) | Pass |
| V2-007-WB-02 | P2 | `test_profile_picture_field_clean_upload_branches` | field = ProfilePictureField(required=False); field.clean({'action': 'upload', 'file': None}); bad_type = SimpleUploadedFile('doc.txt', b'hello', content_type='text/plain') (+5 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc_no_file.value.code == 'required'; assert exc_bad_type.value.code == 'invalid' (+3 assert) | L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→L330 (Đúng); L330→L331 (Đúng); L330→L332 (Sai); L337→L338 (Đúng); L337→L342 (Sai); L342→L343 (Đúng); L342→L349 (Sai) | Pass |
| V2-007-WB-03 | P3 | `test_profile_picture_field_clean_non_dict_and_unknown_action` | field = ProfilePictureField(required=False) | assert field.clean('not-a-dict') is None; assert field.clean({'action': 'unknown'}) is None | L292→L293 (Đúng); L292→L295 (Sai); L298→L305 (Sai); L305→L312 (Sai); L312→L329 (Sai); L329→thoát hàm (Sai) | Pass |
| V2-007-WB-04 | P4 | `test_profile_picture_field_clean_keep_and_remove_branches` | optional_field = ProfilePictureField(required=False, current_picture=None); required_no_pic = ProfilePictureField(required=True, current_picture=None); required_no_pic.clean({'action': 'keep'}) (+2 thiết lập) | assert optional_field.clean({'action': 'keep'}) is None; assert optional_field.clean({'action': 'remove'}) is False; Ném ngoại lệ (pytest.raises(ValidationError)) (+3 assert) | L292→L295 (Sai); L298→L299 (Đúng); L298→L305 (Sai); L299→L300 (Đúng); L299→L303 (Sai); L305→L306 (Đúng); L306→L307 (Đúng); L306→L310 (Sai) | Pass |
