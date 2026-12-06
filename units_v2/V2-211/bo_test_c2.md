# V2-211 · `DocumentedI18nField.to_representation` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 32–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_211_DocumentedI18nField_to_representation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-211-WB-01 | `START → 1 → 2 → EXIT` | L34→L35 (Đúng) |
| P2 | V2-211-WB-02 | `START → 1 → 3 → EXIT` | L34→L36 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-211-WB-01 | P1 | `test_V2_211_C2_branch_L34_true_override_locale_returns_str` | super_mock = MagicMock(return_value={'en': 'Hello'}); field = DocumentedI18nField(); field.parent = SimpleNamespace(context={'override_locale': 'en'}) (+1 thiết lập) | assert result == '12345'; super_mock.assert_not_called() | L34→L35 (Đúng) | Pass |
| V2-211-WB-02 | P2 | `test_V2_211_C2_branch_L34_false_no_override_calls_super` | super_mock = MagicMock(return_value={'en': 'Hello'}); field = DocumentedI18nField(); field.parent = SimpleNamespace(context={'override_locale': ''}) (+2 thiết lập) | assert result == {'en': 'Hello'}; super_mock.assert_called_once_with(value) | L34→L36 (Sai) | Pass |
