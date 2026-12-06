# V2-123 · `UserForm.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 399–419)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_123_UserForm_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 9`, `E = 11`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)
- Số ca kiểm thử thực tế: **4 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-123-WB-01 | `START → 1 → 2 → EXIT` | L409→L410 (Đúng) |
| P2 | V2-123-WB-02 | `START → 1 → 3 → 4 → EXIT` | L409→L412 (Sai); L412→L413 (Đúng) |
| P3 | V2-123-WB-03 | `START → 1 → 3 → 5 → 6 → EXIT` | L409→L412 (Sai); L412→L415 (Sai); L415→L416 (Đúng) |
| P4 | V2-123-WB-04 | `START → 1 → 3 → 5 → 7 → EXIT` | L409→L412 (Sai); L412→L415 (Sai); L415→L418 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-123-WB-01 | P1 | `test_c2_missing_both_login_and_register` | form = _make_form(monkeypatch, {}, rate_limited=False); form.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert str(form.FIELDS_ERROR) in str(exc.value) | L409→L410 (Đúng) | Pass |
| V2-123-WB-02 | P2 | `test_c2_rate_limited` | form = _make_form(monkeypatch, {'login_email': 'a@b.c', 'login_password': 'pw'}, rate_lim…; form.clean() | Ném ngoại lệ (pytest.raises(ValidationError)); assert exc.value.code == 'rate_limit' | L409→L412 (Sai); L412→L413 (Đúng) | Pass |
| V2-123-WB-03 | P3 | `test_c2_login_branch` | form = _make_form(monkeypatch, {'login_email': 'a@b.c', 'login_password': 'pw'}, rate_lim… | assert form.clean() == {'flow': 'login'}; assert form.is_registration is False; form._clean_login.assert_called_once() | L409→L412 (Sai); L412→L415 (Sai); L415→L416 (Đúng) | Pass |
| V2-123-WB-04 | P4 | `test_c2_register_branch` | form = _make_form(monkeypatch, {'register_email': 'u@e.c', 'register_password': 'pw', 're… | assert form.clean() == {'flow': 'register'}; assert form.is_registration is True; form._clean_register.assert_called_once() | L409→L412 (Sai); L412→L415 (Sai); L415→L418 (Sai) | Pass |
