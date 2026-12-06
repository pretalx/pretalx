# V2-185 · `SpeakerProfileForm.save` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 159–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_185_SpeakerProfileForm_save.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-185-WB-01 | `START → 1 → 2 → 3 → 4 → 5 → EXIT` | L162→L163 (Đúng); L166→L167 (Đúng) |
| P2 | V2-185-WB-02 | `START → 1 → 3 → 5 → EXIT` | L162→L166 (Sai); L166→L170 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-185-WB-01 | P1 | `test_V2_185_C2_01_both_fields_present_true_true` | avatar_field = SimpleNamespace(save=MagicMock()); avail_field = SimpleNamespace(save=MagicMock()); form, super_save, apply_stub = _setup_form(monkeypatch, fields={'avatar': avatar_field, '… (+1 thiết lập) | assert result is form.instance; assert form.instance.name == 'Alice'; super_save.assert_called_once_with(commit=False) (+3 assert) | L162→L163 (Đúng); L166→L167 (Đúng) | Pass |
| V2-185-WB-02 | P2 | `test_V2_185_C2_02_neither_field_present_false_false` | form, super_save, apply_stub = _setup_form(monkeypatch, fields={}, cleaned_data={'name': …; result = form.save() | assert result is form.instance; assert form.instance.name == 'Bob'; super_save.assert_called_once_with() (+1 assert) | L162→L166 (Sai); L166→L170 (Sai) | Pass |
