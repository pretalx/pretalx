# V2-378 · `annotate_requires_signup` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/domain/queries/submission.py` (dòng 218–236)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_378_annotate_requires_signup.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-378-WB-01 | `START → 1 → 3 → EXIT` | L219→L221 (Sai) |
| P2 | V2-378-WB-02 | `START → 1 → 3 → EXIT` | L219→L221 (Sai) |
| P3 | V2-378-WB-03 | `START → 1 → 2 → EXIT` | L219→L220 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-378-WB-01 | P1 | `test_V2_378_C2_L219_false_with_target` | annotated = object(); qs = SimpleNamespace(query=SimpleNamespace(annotations={}), annotate=MagicMock(return_val…; result = annotate_requires_signup(qs, target='submission') (+1 thiết lập) | assert result is annotated; assert expr[1][0] == ('When', {'submission__attendee_signup_required': True}, ('Value', True)); assert expr[1][3] == ('When', {'submission__submission_type__attendee_signup_required': True}, … | L219→L221 (Sai) | Pass |
| V2-378-WB-02 | P2 | `test_V2_378_C2_L219_false_no_target` | annotated = object(); qs = SimpleNamespace(query=SimpleNamespace(annotations={}), annotate=MagicMock(return_val…; result = annotate_requires_signup(qs, target=None) (+1 thiết lập) | assert result is annotated; qs.annotate.assert_called_once(); assert expr == ('Case', (('When', {'attendee_signup_required': True}, ('Value', True)), ('When', {'attendee_s… | L219→L221 (Sai) | Pass |
| V2-378-WB-03 | P3 | `test_V2_378_C2_L219_true_already_annotated` | qs = SimpleNamespace(query=SimpleNamespace(annotations={'_annotated_requires_signup': Tru… | assert annotate_requires_signup(qs) is qs; qs.annotate.assert_not_called() | L219→L220 (Đúng) | Pass |
