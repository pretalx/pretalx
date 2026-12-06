# V2-024 · `CfPEditorField.post` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 1301–1345)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_024_CfPEditorField_post.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 23`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)
- Số ca kiểm thử thực tế: **3 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-024-WB-01 | `START → 1 → 2 → EXIT` | L1307→L1308 (Đúng) |
| P2 | V2-024-WB-02 | `START → 1 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14 → 15 → EXIT` | L1307→L1316 (Sai); L1316→L1317 (Đúng); L1321→L1322 (Đúng); L1325→L1326 (Đúng); L1329→L1330 (Đúng); L1331→L1332 (Đúng); L1333→L1334 (Đúng) |
| P3 | V2-024-WB-03 | `START → 1 → 3 → 5 → 7 → 9 → 11 → 13 → 15 → EXIT` | L1307→L1316 (Sai); L1316→L1319 (Sai); L1321→L1325 (Sai); L1325→L1329 (Sai); L1329→L1331 (Sai); L1331→L1333 (Sai); L1333→L1336 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-024-WB-01 | P1 | `test_c2_L1307_true_invalid_form` | req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=_FakeCfP())); resp = CfPEditorField.post(_make_view(), req) | assert resp.rendered_template == 'orga/cfp/editor.html#field-modal' | L1307→L1308 (Đúng) | Pass |
| V2-024-WB-02 | P2 | `test_c2_all_optional_branches_true` | form = _FakeForm(valid=True, fields={'visibility': True, 'min_length': True, 'max_length'…; cfp = _FakeCfP({}); req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp)) (+1 thiết lập) | assert cfp.fields['custom'] == {'init': 1, 'visibility': 'required', 'min_length': 5, 'max_length': 100, 'min…; assert cfp.saved is True; assert resp['HX-Trigger'] == 'closeModal' | L1307→L1316 (Sai); L1316→L1317 (Đúng); L1321→L1322 (Đúng); L1325→L1326 (Đúng); L1329→L1330 (Đúng); L1331→L1332 (Đúng); L1333→L1334 (Đúng) | Pass |
| V2-024-WB-03 | P3 | `test_c2_all_optional_branches_false` | form = _FakeForm(valid=True, fields={'visibility': True}, cleaned_data={'visibility': 'do…; cfp = _FakeCfP({'title': {'visibility': 'required'}}); req = SimpleNamespace(POST={}, event=SimpleNamespace(cfp=cfp)) (+1 thiết… | assert cfp.fields['title'] == {'visibility': 'do_not_ask'}; assert cfp.saved is True; assert resp.rendered_template == 'orga/cfp/editor.html#step-content-inner' | L1307→L1316 (Sai); L1316→L1319 (Sai); L1321→L1325 (Sai); L1325→L1329 (Sai); L1329→L1331 (Sai); L1331→L1333 (Sai); L1333→L1336 (Sai) | Pass |
