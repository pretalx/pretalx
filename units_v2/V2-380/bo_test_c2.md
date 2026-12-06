# V2-380 · `signed_up_submission_codes` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 391–398)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_380_signed_up_submission_codes.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-380-WB-01 | `START → 1 → 3 → EXIT` | L392→L394 (Sai) |
| P2 | V2-380-WB-02 | `START → 1 → 2 → EXIT` | L392→L393 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-380-WB-01 | P1 | `test_V2_380_C2_L392_false_authenticated_user` | distinct_mock = MagicMock(return_value=['CODE1', 'CODE2']); values_list_mock = MagicMock(return_value=SimpleNamespace(distinct=distinct_mock)); stub_fn = MagicMock(return_value=SimpleNamespace(values_list=values_list_mo… | assert result == {'CODE1', 'CODE2'}; stub_fn.assert_called_once_with(event, user); values_list_mock.assert_called_once_with('code', flat=True) (+1 assert) | L392→L394 (Sai) | Pass |
| V2-380-WB-02 | P2 | `test_V2_380_C2_L392_true_anonymous_user` | stub_fn = MagicMock(); result = signed_up_submission_codes(SimpleNamespace(slug='e'), SimpleNamespace(is_anonymo… | assert result == set(); stub_fn.assert_not_called() | L392→L393 (Đúng) | Pass |
