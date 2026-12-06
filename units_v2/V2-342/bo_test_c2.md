# V2-342 · `TeamView.invite_form` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/organiser.py` (dòng 102–108)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_342_TeamView_invite_form.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-342-WB-01 | `START → 1 → 2 → EXIT` | L103→L104 (Đúng) |
| P2 | V2-342-WB-02 | `START → 1 → 3 → EXIT` | L103→L105 (Sai) |
| P3 | V2-342-WB-03 | `START → 1 → 2 → EXIT` | L103→L104 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-342-WB-01 | P1 | `test_c2_branch_L103_to_L104_true_no_object` | form_cls = MagicMock(); view = TeamView(); view.action = 'update' (+2 thiết lập) | assert view.invite_form is None; form_cls.assert_not_called() | L103→L104 (Đúng) | Pass |
| V2-342-WB-02 | P2 | `test_c2_branch_L103_to_L105_false_bound_and_unbound` | bound_sentinel = object(); unbound_sentinel = object(); form_cls = MagicMock(side_effect=[bound_sentinel, unbound_sentinel]) (+9 thiết lập) | assert view_bound.invite_form is bound_sentinel; assert view_unbound.invite_form is unbound_sentinel; assert form_cls.call_args_list[0].args == (post_data,) (+3 assert) | L103→L105 (Sai) | Pass |
| V2-342-WB-03 | P3 | `test_c2_branch_L103_to_L104_true_invalid_action` | form_cls = MagicMock(); view = TeamView(); view.action = 'list' (+2 thiết lập) | assert view.invite_form is None; form_cls.assert_not_called() | L103→L104 (Đúng) | Pass |
