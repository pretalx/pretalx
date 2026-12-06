# V2-307 · `MailTemplate.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/models/templates.py` (dòng 102–116)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_307_MailTemplate_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 7`, `V(G) = 3`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-307-WB-01 | `START → 1 → 2 → EXIT` | L109→L110 (Đúng) |
| P2 | V2-307-WB-02 | `START → 1 → 3 → EXIT` | L109→L111 (Sai) |
| P3 | V2-307-WB-03 | `START → 1 → 3 → 4 → EXIT` | L109→L111 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-307-WB-01 | P1 | `test_V2_307_C2_branch_L109_true_skip_when_empty` | super_mock, validator = _stub_clean(monkeypatch); tmpl = _make_template(text='', event_id=1) | assert tmpl.clean() is None; super_mock.assert_called_once(); validator.assert_not_called() | L109→L110 (Đúng) | Pass |
| V2-307-WB-02 | P2 | `test_V2_307_C2_branch_L109_false_validate_ok` | super_mock, validator = _stub_clean(monkeypatch); event = SimpleNamespace(slug='ev'); tmpl = _make_template(text='Valid text', event_id=5, event=event) | assert tmpl.clean() is None; super_mock.assert_called_once(); validator.assert_called_once_with('Valid text', ['PH'], event) | L109→L111 (Sai) | Pass |
| V2-307-WB-03 | P3 | `test_V2_307_C2_branch_L115_except_validation_error` | validator = MagicMock(side_effect=ValidationError(['Bad link 1', 'Bad link 2'])); super_mock, _ = _stub_clean(monkeypatch, validator=validator); event = SimpleNamespace(slug='ev') (+2 thiết lập) | Ném ngoại lệ (pytest.raises(ValidationError)); super_mock.assert_called_once(); assert exc_info.value.message_dict == {'text': ['Bad link 1', 'Bad link 2']} | L109→L111 (Sai) | Pass |
