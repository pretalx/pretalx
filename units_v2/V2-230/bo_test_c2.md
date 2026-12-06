# V2-230 · `SubmissionsEditView.formset` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/views/user.py` (dòng 439–460)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_230_SubmissionsEditView_formset.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **2 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-230-WB-01 | `START → 1 → 2 → EXIT` | L440→L441 (Đúng) |
| P2 | V2-230-WB-02 | `START → 1 → 3 → EXIT` | L440→L442 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-230-WB-01 | P1 | `test_submissions_edit_view_formset_disabled_branch` | factory_mock = MagicMock(); view = SubmissionsEditView.__new__(SubmissionsEditView); view.__dict__['_resources_enabled'] = False (+2 thiết lập) | assert view.formset is None; factory_mock.assert_not_called() | L440→L441 (Đúng) | Pass |
| V2-230-WB-02 | P2 | `test_submissions_edit_view_formset_enabled_branches` | out1, out2 = (object(), object()); formset_cls = MagicMock(side_effect=[out1, out2]); empty_qs = object() (+9 thiết lập) | assert view_post.formset is out1; assert view_get.formset is out2 | L440→L442 (Sai) | Pass |
