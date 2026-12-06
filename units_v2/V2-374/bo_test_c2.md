# V2-374 · `apply_signup_capacity_defaults` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/release.py` (dòng 118–142)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_374_apply_signup_capacity_defaults.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-374-WB-01 | `START → 1 → 2 → EXIT` | L124→L125 (Đúng) |
| P2 | V2-374-WB-02 | `START → 1 → 3 → EXIT` | L124→L126 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-374-WB-01 | P1 | `test_V2_374_C2_branch_L124_true_feature_flag_off` | filter_mock, apply_mock = _stub_query_pipeline(monkeypatch, []); event = SimpleNamespace(get_feature_flag=MagicMock(return_value=False)); schedule = SimpleNamespace(event=event) | assert apply_signup_capacity_defaults(schedule) is None; filter_mock.assert_not_called(); apply_mock.assert_not_called() | L124→L125 (Đúng) | Pass |
| V2-374-WB-02 | P2 | `test_V2_374_C2_branch_L124_false_feature_flag_on` | event = SimpleNamespace(get_feature_flag=MagicMock(return_value=True)); schedule = SimpleNamespace(event=event); _, apply_mock = _stub_query_pipeline(monkeypatch, []) (+6 thiết lập) | apply_mock.assert_called_once_with(event, [], user=None); apply_mock2.assert_called_once_with(event, [(s1, 10), (s2, 20)], user=user) | L124→L126 (Sai) | Pass |
