# V2-331 · `AccessCodeView.get_form_kwargs` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 776–783)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_331_AccessCodeView_get_form_kwargs.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-331-WB-01 | `START → 1 → 3 → EXIT` | L778→L783 (Sai) |
| P2 | V2-331-WB-02 | `START → 1 → 2 → 3 → EXIT` | L778→L781 (Đúng) |
| P3 | V2-331-WB-03 | `START → 1 → 3 → EXIT` | L778→L783 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-331-WB-01 | P1 | `test_v2_331_c2_branch_false_track_not_found` | view = AccessCodeView(); view.request = SimpleNamespace(GET={'track': '404'}, event=SimpleNamespace(tracks=SimpleN… | assert view.get_form_kwargs() == {'k': 2} | L778→L783 (Sai) | Pass |
| V2-331-WB-02 | P2 | `test_v2_331_c2_branch_true_track_found` | track_obj = SimpleNamespace(pk=1); view = AccessCodeView(); view.request = SimpleNamespace(GET={'track': '1'}, event=SimpleNamespace(tracks=SimpleNam… (+1 thiết lập) | assert kwargs['initial']['tracks'] == [track_obj] | L778→L781 (Đúng) | Pass |
| V2-331-WB-03 | P3 | `test_v2_331_c2_branch_false_no_track_in_get` | view = AccessCodeView(); filter_mock = MagicMock(); view.request = SimpleNamespace(GET={}, event=SimpleNamespace(tracks=SimpleNamespace(filte… | assert view.get_form_kwargs() == {'k': 1}; filter_mock.assert_not_called() | L778→L783 (Sai) | Pass |
