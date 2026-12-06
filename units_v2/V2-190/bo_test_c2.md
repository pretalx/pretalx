# V2-190 · `validate_email_unique` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/validators.py` (dòng 8–27)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_190_validate_email_unique.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-190-WB-01 | `START → 1 → 2 → 3 → EXIT` | L18→L19 (Đúng); L20→thoát hàm (Sai) |
| P2 | V2-190-WB-02 | `START → 1 → 3 → 4 → EXIT` | L18→L20 (Sai); L20→L21 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-190-WB-01 | P1 | `test_V2_190_C2_01_exclude_user_present_and_no_collision` | qs = _fake_qs(exists_result=False) | assert validate_email_unique('a@b.com', exclude_user=SimpleNamespace(pk=42)) is None; qs.exclude.assert_called_once_with(pk=42); qs.filter.assert_called_once_with(email__iexact='a@b.com') | L18→L19 (Đúng); L20→thoát hàm (Sai) | Pass |
| V2-190-WB-02 | P2 | `test_V2_190_C2_02_exclude_user_none_and_collision_raises` | qs = _fake_qs(exists_result=True); validate_email_unique('dup@b.com', exclude_user=None) | Ném ngoại lệ (pytest.raises(ValidationError)); assert 'email' in exc_info.value.message_dict; qs.exclude.assert_not_called() (+1 assert) | L18→L20 (Sai); L20→L21 (Đúng) | Pass |
