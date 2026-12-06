# V2-237 · `CssField.clean` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 214–220)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_237_CssField_clean.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **1 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-237-WB-01 | `START → 1 → 2 → 3 → EXIT ; START → 1 → 3 → EXIT` | L217→L218 (Đúng); L217→L220 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-237-WB-01 | P1 | `test_css_field_clean_runs_tail_validation_only_when_empty` | field = CssField(required=False); validate_calls = []; run_calls = [] (+4 thiết lập) | assert result_empty is None; assert validate_calls == [None]; assert run_calls == [None] (+3 assert) | L217→L218 (Đúng); L217→L220 (Sai) | Pass |
